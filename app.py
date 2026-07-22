import os
import sys
import re
import torch
from flask import Flask, render_template, request, jsonify, send_file
from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer

# Monkey-patch DynamicCache compatibility for get_max_length in newer transformers
try:
    from transformers.cache_utils import DynamicCache
    if not hasattr(DynamicCache, "get_max_length"):
        DynamicCache.get_max_length = lambda self, *args, **kwargs: getattr(self, "get_seq_length", lambda *a, **kw: None)()
except Exception:
    pass

app = Flask(__name__)

# Hugging Face Model ID
MODEL_ID = "Nanbeige/Nanbeige4.2-3B"

print(f"[*] Loading model and tokenizer from Hugging Face: {MODEL_ID}...")

# 1. Load model config and fix RoPE scaling compatibility with transformers
config = AutoConfig.from_pretrained(MODEL_ID, trust_remote_code=True)
if hasattr(config, "rope_scaling"):
    if isinstance(config.rope_scaling, dict) and "factor" not in config.rope_scaling:
        config.rope_scaling = None

# 2. Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_ID,
    use_fast=False,
    trust_remote_code=True
)

# 3. Load model with low CPU memory usage and auto precision
device = "cuda" if torch.cuda.is_available() else "cpu"
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    config=config,
    torch_dtype="auto",
    low_cpu_mem_usage=True,
    trust_remote_code=True
).to(device)
print(f"[+] Model loaded successfully on {device}.")


def format_nanbeige_prompt(prompt: str, enable_thinking: bool = True, tool_format: str = "xml") -> str:
    """
    Formats prompt into Nanbeige 4.2-3B chat template format.
    """
    system_prompt = (
        "You are Nanbeige4.2-3B, a compact agentic model.\n"
        "If reasoning is enabled, enclose internal thinking inside <think>...</think> tags.\n"
    )
    if tool_format == "xml":
        system_prompt += (
            "Available tool: <tool>python_executor</tool>\n"
            "Format tool calls as: <tool_call><name>python_executor</name>"
            "<parameters>{\"code\": \"...\"}</parameters></tool_call>\n"
        )

    formatted_prompt = (
        f"<|im_start|>system\n{system_prompt}<|im_end|>\n"
        f"<|im_start|>user\n{prompt}<|im_end|>\n"
        f"<|im_start|>assistant\n"
    )

    if enable_thinking:
        formatted_prompt += "<think>\n"

    return formatted_prompt


def parse_nanbeige_response(raw_text: str):
    """
    Parses model generation output to extract <think> reasoning trace, <tool_call> XML, and final response.
    """
    think_match = re.search(r'<think>(.*?)(?:</think>|$)', raw_text, re.DOTALL)
    thinking_trace = think_match.group(1).strip() if think_match else "No thinking trace generated."

    tool_match = re.search(r'<tool_call>(.*?)</tool_call>', raw_text, re.DOTALL)
    tool_call_text = f"<tool_call>{tool_match.group(1).strip()}</tool_call>" if tool_match else "No tool calls executed."

    clean_output = re.sub(r'<think>.*?</think>', '', raw_text, flags=re.DOTALL)
    clean_output = re.sub(r'<tool_call>.*?</tool_call>', '', clean_output, flags=re.DOTALL).strip()

    return {
        "thinking": thinking_trace,
        "tool_calls": tool_call_text,
        "output": clean_output
    }


def query_nanbeige_agent(prompt: str, enable_thinking: bool = True, temperature: float = 0.6, tool_format: str = "xml"):
    """
    Runs inference directly on the loaded Hugging Face Nanbeige 4.2-3B model.
    """
    formatted_prompt = format_nanbeige_prompt(prompt, enable_thinking, tool_format)
    model_device = next(model.parameters()).device
    inputs = tokenizer(formatted_prompt, add_special_tokens=False, return_tensors="pt").input_ids.to(model_device)

    gen_kwargs = {
        "max_new_tokens": 2048,
        "eos_token_id": 166101,
        "use_cache": False
    }
    if temperature > 0.0:
        gen_kwargs.update({
            "do_sample": True,
            "temperature": temperature,
            "top_p": 0.95,
            "top_k": 20
        })
    else:
        gen_kwargs.update({"do_sample": False})

    outputs = model.generate(inputs, **gen_kwargs)
    raw_text = tokenizer.decode(outputs[0][len(inputs[0]):], skip_special_tokens=True)
    return parse_nanbeige_response(raw_text)


def generate_outputs_md():
    """Generates outputs.md report file."""
    sample_prompt = "Perform SWE-Bench Verified code refactoring and rubric analysis."
    result = query_nanbeige_agent(sample_prompt, enable_thinking=True, temperature=0.6, tool_format="xml")

    content = (
        f"# Nanbeige 4.2 Agent Execution Output\n\n"
        f"## Stream-of-Thought Reasoning\n```xml\n{result['thinking']}\n```\n\n"
        f"## XML Tool Call Trace\n```xml\n{result['tool_calls']}\n```\n\n"
        f"## Output Summary\n{result['output']}\n"
    )

    with open("outputs.md", "w", encoding="utf-8") as f:
        f.write(content)


@app.route("/")
def index():
    return render_template("index.html", model_name=MODEL_ID)


@app.route("/run", methods=["POST"])
def run_agent():
    try:
        data = request.get_json() or {}
        prompt = data.get("prompt", "Default agentic analysis task")
        enable_thinking = data.get("enable_thinking", True)
        temperature = float(data.get("temperature", 0.6))
        tool_format = data.get("tool_format", "xml")

        res = query_nanbeige_agent(prompt, enable_thinking, temperature, tool_format)
        return jsonify(res)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@app.route("/download-report")
def download_report():
    if not os.path.exists("outputs.md"):
        generate_outputs_md()
    return send_file("outputs.md", as_attachment=True)


if __name__ == "__main__":
    if "--test" in sys.argv:
        generate_outputs_md()
        print("[+] Test completed. outputs.md generated successfully.")
        sys.exit(0)

    print(f"[*] Starting Nanbeige 4.2 Local Agent Studio on http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=False)
