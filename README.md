# Nanbeige 4.2 Local Agent Studio

<div align="center">
  <a href="https://youtu.be/OW9lnz6_NVQ">
    <img src="https://img.youtube.com/vi/OW9lnz6_NVQ/0.jpg" alt="Nanbeige 4.2 Dropped: Run The Tiny AI KING Locally Without GPU">
  </a>
  <h3>📺 <a href="https://youtu.be/OW9lnz6_NVQ">Watch the full tutorial on YouTube</a></h3>
</div>

<div align="center">

![Nanbeige 4.2](https://img.shields.io/badge/Model-Nanbeige4.2--3B-7c3aed?style=for-the-badge&logo=huggingface)
![Source](https://img.shields.io/badge/Source-Hugging_Face-ff9900?style=for-the-badge&logo=huggingface)
![Architecture](https://img.shields.io/badge/Architecture-Looped_Transformer-3b82f6?style=for-the-badge)
![License](https://img.shields.io/badge/License-Apache_2.0-10b981?style=for-the-badge)

**A high-performance local web studio and agent engine powered by Nanbeige4.2-3B from Hugging Face for multi-step reasoning, XML tool calling, and automated report generation.**

</div>

---

## ⚡ Overview

**Nanbeige 4.2 Local Agent Studio** integrates directly with `Nanbeige/Nanbeige4.2-3B` from Hugging Face. Utilizing its 3B non-embedding parameter Looped Transformer architecture, it runs agentic multi-step tool calls, structured reasoning traces (`<think>` tags), and automated report compilation.

---

## 🔄 Agent Execution Architecture

<div align="center">

```
 ┌────────────────────────────────────────────────────────┐
 │                 👤 User Input Prompt                   │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │       📝 Format ChatML Prompt with <think> Tag         │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │    🧠 Nanbeige 4.2-3B Model Inference (Hugging Face)   │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │       🔍 Regex Parser (parse_nanbeige_response)        │
 └───────┬───────────────────┼────────────────────┬───────┘
         │                   │                    │
         ▼                   ▼                    ▼
┌──────────────────┐ ┌────────────────┐ ┌──────────────────┐
│💭 Reasoning Trace│ │ 🛠️ XML Tool    │ │💬 Final Answer   │
│   (<think>)      │ │    Payload     │ │     Output       │
└────────┬─────────┘ └───────┬────────┘ └────────┬─────────┘
         │                   │                   │
         └───────────────────┼───────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │      📊 Render Web Dashboard & Export outputs.md       │
 └────────────────────────────────────────────────────────┘
```

</div>

---

## 🚀 Quickstart & Installation

### 1. Download Model from Hugging Face

Download the official model directly from Hugging Face:

```powershell
pip install huggingface_hub transformers torch accelerate
huggingface-cli download Nanbeige/Nanbeige4.2-3B
```

### 2. Environment Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Run Studio

```powershell
python app.py
```
Open `http://127.0.0.1:5000` in your web browser.

---

## 💻 Hugging Face Python Usage

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "Nanbeige/Nanbeige4.2-3B"

tokenizer = AutoTokenizer.from_pretrained(
    model_id,
    use_fast=False,
    trust_remote_code=True
)
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    torch_dtype="auto",
    device_map="auto",
    trust_remote_code=True
)
```

---

## 🛠️ Tech Stack

- **Core Model**: `Nanbeige/Nanbeige4.2-3B` (Hugging Face Transformers)
- **Backend Framework**: Python 3.12, Flask, Torch, Transformers, Jinja2
- **Agent Scaffolding**: XML Tool Parser, Multi-Turn Thinking Trace (`enable_thinking`, `preserve_thinking`)
- **Frontend UI**: Vanilla CSS3 (Glassmorphic dark design), Modern HTML5, Asynchronous JavaScript

---

## 📂 File Architecture

| File | Purpose |
| :--- | :--- |
| `app.py` | Flask Web Server & Hugging Face Nanbeige Agent Engine |
| `templates/index.html` | Visual dashboard with reasoning visualizer & report downloader |
| `outputs.md` | Generated markdown execution report & analysis output |
| `requirements.txt` | Python dependencies (`flask`, `transformers`, `torch`, `huggingface_hub`) |

---

## 🎯 5 Key Use Cases

1. 🤖 **Local Code Agent**: Automated bug detection, refactoring, and test-case generation using SWE-Bench verified scaffolds.
2. 📄 **Office PDF & Document QA**: Zero-hint rubric analysis over dense document collections.
3. 🔍 **Deep Research Assistant**: Multi-step iterative search, synthesis, and structured report compilation.
4. 🛠️ **XML Tool Call Pipeline**: Seamless integration with local execution tools, shell commands, and API endpoints.
5. 🧠 **Stream-of-Thought Audit**: Audit internal reasoning steps (`<think>` tags) prior to tool execution for explainable AI safety.

---

## 🔮 5 Future Roadmap Features

1. 🌐 **Native MCP (Model Context Protocol) Server Integration** for live browser & OS automation.
2. 📊 **Direct Benchmark Evaluator Interface** to run GDPval and LiveCodeBench suites locally.
3. ⚡ **vLLM & SGLang High-Throughput Inference Engine Toggle** for batch processing.
4. 🔄 **LoopSplit Visualizer** step-by-step depth attention layer inspection.
5. 💾 **Persistent Session Storage** with vector retrieval over local knowledge bases.

---

## 🧪 Testing & Verification

Run the automated test runner:

```powershell
python app.py --test
```

---

## 🔑 Keywords

`Nanbeige 4.2` `Nanbeige 3B` `Local AI` `Agentic LLM` `Hugging Face` `Looped Transformer` `XML Tool Calling` `SWE-Bench` `Offline AI` `PyTorch` `Flask AI Studio`

