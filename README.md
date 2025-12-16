# WhatsApp Intent Detection Engine (v1)

A local, rule + machine learning based intent classification engine designed to filter and manage WhatsApp leads before human involvement.

---

## 🚀 What this project does

This system classifies incoming WhatsApp-style messages into three intent categories:

- **cold** – greetings, identity checks, non-business messages  
- **unclear** – vague interest or service-related queries  
- **qualified** – clear buying intent (pricing, demo, plans, quotation)

The goal is simple:  
👉 **Only notify the business owner when a lead is actually serious.**

---

## ❌ What this project is NOT

- ❌ Not a hosted API  
- ❌ Not a plug-and-play chatbot  
- ❌ Not a fully autonomous “self-learning AI”  
- ❌ Not connected to WhatsApp directly  

This is a **local engine** meant to be embedded into a backend, automation flow, or WhatsApp integration.

---

## 🧠 Architecture Overview

Incoming Message
↓
Intent Engine (Rules + ML)
↓
Auto Reply Layer (optional LLM / Ollama)
↓
Lead State Logic (time + replies)
↓
Owner Notification (only hot leads)

yaml
Copy code

Key design principle:  
**Decision-making and conversation are strictly separated.**

---

## 🧩 Decision Logic

1. **Rule-based filtering**  
   - Blocks noise (hi, hello, who is this, etc.)

2. **ML-based intent detection**  
   - Identifies business intent from message content

3. **Safety logic**  
   - Prevents false positives  
   - Low-confidence predictions are downgraded unless business keywords are present

---

## 🔁 Lead Lifecycle (Sales Logic)

- Price / demo shared  
- If user replies → lead stays **hot**  
- If user does not reply within a time window → lead becomes **auto-cold**

This reflects real-world sales behavior and avoids dashboard pollution.

---

## ▶️ How to Run (Local)

### Requirements
- Python 3.10+
- Windows / Linux / macOS

### Run with auto setup
```bash
whatsapp-intent.bat
The script:

checks Python & pip

installs required packages

runs the intent engine

Manual run
bash
Copy code
python run.py
📂 Project Structure (Production)
pgsql
Copy code
Prod/
├── model/
│   └── whatsapp_intent_v1_prod.joblib
├── schema.py
├── rules.py
├── inference.py
├── predict_intent.py
├── run.py
├── requirements.txt
├── whatsapp-intent.bat
├── VERSION
└── README.md
Training, experiments, and dataset generation are kept separate.

📌 Intended Use Cases
WhatsApp lead filtering

CRM pre-processing

Sales automation pipelines

AI-assisted customer qualification

Backend systems requiring controlled LLM usage

⚠️ Disclaimer
This project demonstrates an AI-assisted lead intent system.
It requires human validation and business logic integration before real-world deployment.
