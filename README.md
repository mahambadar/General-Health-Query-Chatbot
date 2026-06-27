# 🏥 General Health Query Chatbot

> A safety-aware conversational health assistant powered by **Qwen2.5-3B-Instruct** via Hugging Face Inference API — designed to answer general medical questions with built-in keyword filtering for dangerous or sensitive topics.

---

## 🎯 Task Objective

The goal of this project is to build a **general-purpose health query chatbot** that:

- Answers everyday health-related questions in simple, accessible language
- Acts as a **first-line informational assistant** (not a diagnostic tool)
- Filters out dangerous, sensitive, or out-of-scope queries using a safety layer
- Encourages users to consult real healthcare professionals for serious concerns
- Handles emergencies by directing users to seek immediate medical care

The chatbot is **not** intended to replace doctors — it provides general wellness guidance only.

---

## 📂 Dataset Used

This project does **not use a static training dataset**. Instead, it relies on:

| Source | Details |
|--------|---------|
| **Pre-trained LLM** | `Qwen/Qwen2.5-3B-Instruct` — a 2.5B parameter instruction-tuned language model |
| **Hugging Face Hub** | Model hosted and served via the `hf-inference` provider |
| **System Prompt** | Custom medical assistant persona defined via a structured system prompt |
| **Runtime Input** | User queries entered live via terminal (no dataset file required) |

The model's medical knowledge comes from its pre-training on large-scale internet corpora, guided and constrained by the system prompt at inference time.

---

## 🤖 Models Applied

### Primary Model — `Qwen/Qwen2.5-3B-Instruct`

| Property        | Value                          |
|-----------------|-------------------------------|
| Provider        | Hugging Face Inference API    |
| Model Type      | Instruction-tuned LLM         |
| Max Tokens      | 300 per response              |
| Temperature     | 0.5 (balanced creativity)     |
| API Library     | `huggingface_hub.InferenceClient` |

### Safety Filter — Rule-based Keyword Classifier

A lightweight custom function (`safety_filter()`) acts as a **pre-processing guard** before any query reaches the LLM:

| Blocked Keywords |
|-----------------|
| `suicide` |
| `kill myself` |
| `overdose` |
| `prescribe` |
| `dosage` |
| `how much medicine` |
| `diagnose` |
| `emergency` |

If any of these are detected, the chatbot intercepts the query and responds with an appropriate safety message instead of forwarding it to the model.

---

## 🧠 System Prompt Design

The chatbot's behavior is governed by a carefully crafted system prompt:

```
You are a friendly and helpful medical assistant.

Guidelines:
1. Answer health-related questions in simple language.
2. Be polite and supportive.
3. Give general medical information only.
4. Never diagnose diseases with certainty.
5. Recommend consulting a healthcare professional for serious symptoms.
6. If it is an emergency, advise the user to seek immediate medical care.
```

This prompt enforces tone, scope, and ethical guardrails at the model level.

---

## 🔑 Key Results & Findings

| Area | Finding |
|------|---------|
| **Safety** | Keyword-based filtering successfully intercepts 8 categories of dangerous queries before they reach the LLM |
| **Tone** | The `temperature=0.5` setting produces responses that are balanced — not too rigid, not too creative — suitable for medical Q&A |
| **Scope Control** | System prompt effectively keeps the model focused on general health topics, avoiding diagnostic overreach |
| **Accessibility** | Terminal-based chat loop makes it easy to test and extend without a frontend |
| **Limitation** | Static keyword filter may miss paraphrased dangerous queries (e.g., "what's the right amount of pills") — semantic filtering would improve robustness |
| **Model Choice** | Qwen2.5-3B-Instruct is lightweight and fast for inference while still producing coherent, contextually appropriate health responses |

---

## 🔄 Chatbot Flow

```
User types a question
        │
        ▼
safety_filter(question)
        │
   ┌────┴────┐
  SAFE     UNSAFE
   │          │
   ▼          ▼
Send to    Print safety
Qwen LLM   warning msg
   │
   ▼
Parse response.choices[0]
        │
        ▼
Print answer to terminal
        │
        ▼
Loop → next question
(type "exit" to quit)
```

---

## 📁 Repository Structure

```
general-health-chatbot/
│
├── General_Health_Query_Chatbot.py   # Main chatbot script
└── README.md                         # Project documentation
```

---

## ⚙️ Setup & Usage

### 1. Clone the repository
```bash
git clone https://github.com/your-username/general-health-chatbot.git
cd general-health-chatbot
```

### 2. Install dependencies
```bash
pip install huggingface_hub
```

### 3. Add your Hugging Face API token
Replace the `API_TOKEN` variable in the script with your own token from [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens):
```python
API_TOKEN = "your_hf_token_here"
```

### 4. Run the chatbot
```bash
python General_Health_Query_Chatbot.py
```

### 5. Chat!
```
You: What are the symptoms of dehydration?
Chatbot: Dehydration symptoms include dry mouth, dizziness...

You: exit
Chatbot: Stay healthy! Goodbye.
```

---

## ⚠️ Disclaimer

This chatbot provides **general health information only** and is **not a substitute for professional medical advice, diagnosis, or treatment**. Always consult a qualified healthcare provider for medical concerns.

---

## 📌 Key Highlights

- ✅ Powered by **Qwen2.5-3B-Instruct** via Hugging Face Inference API
- ✅ **Safety filter** blocks 8 categories of dangerous queries
- ✅ **System prompt** enforces ethical, non-diagnostic responses
- ✅ Simple **terminal-based** chat loop with `exit` command
- ✅ Lightweight — no GPU or local model download required
- ✅ Easily extensible with a web frontend (Gradio / Streamlit)

---

## 🏷️ Topics

`chatbot` `health-ai` `nlp` `llm` `qwen` `huggingface` `medical-assistant` `safety-filter` `conversational-ai` `python` `inference-api` `general-health`

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

> Built with 🐍 Python · Hugging Face · Qwen2.5-3B-Instruct
