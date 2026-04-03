# ⚖️ NyayaBot — Indian Legal Assistant

> Ask any legal question. Get answers from real Indian court data. In plain English. Free.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![LangChain](https://img.shields.io/badge/LangChain-RAG-orange)
![Groq](https://img.shields.io/badge/Groq-LLaMA3-purple)
![IndiaKanoon](https://img.shields.io/badge/Data-IndiaKanoon-red)

---

## 🇮🇳 The Problem

Over 5 crore court cases are pending in India today. Most Indians don't know their basic legal rights. A person being stalked doesn't know Section 354D protects them. A worker whose salary is withheld doesn't know the Payment of Wages Act applies to them.

When they search online — they get confusing legal jargon. When they ask ChatGPT — they get vague answers with disclaimers. When they go to a lawyer — they pay ₹2000–5000 just to ask a basic question.

**NyayaBot solves this.** Ask any legal question in plain English. Get answers grounded in real Indian court judgments — instantly and for free.

---

## 💡 What NyayaBot Does

| You Ask | NyayaBot Answers |
|---|---|
| "My landlord won't return my deposit" | Exact law + what to do + helpline |
| "What is punishment for drunk driving?" | Motor Vehicles Act section + fine + steps |
| "My boss fired me without notice" | Industrial Disputes Act + your rights |
| "Someone is stalking me" | IPC 354D + FIR process + helpline 1091 |
| "I got cheated by an online seller" | Consumer Protection Act + complaint portal |

---

## 🏗️ Architecture
User Question
↓
Streamlit Frontend (frontend.py)
↓
FastAPI Backend (app.py)
↓
RAG Pipeline (rag_pipeline.py)
↓
Playwright scrapes IndiaKanoon in real-time
↓
Real court judgment text extracted
↓
Groq LLaMA 3.3 70B explains in plain English
↓
Answer + Real case links shown to user

---

## 🛠️ Tech Stack

| Layer | Technology | Why |
|---|---|---|
| Frontend | Streamlit | Fast UI prototyping |
| Backend | FastAPI | Production-grade REST API |
| LLM | Groq + LLaMA 3.3 70B | Free, fast inference |
| Scraping | Playwright | Bypasses bot detection on IndiaKanoon |
| Data Source | IndiaKanoon.org | India's largest legal database |
| Language | Python 3.13 | Industry standard for AI |

---

## 🚀 How to Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/Hashlee123/Nyayabot.git
cd Nyayabot
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 4. Set up environment variables
Create a `.env` file:
GROQ_API_KEY=your_groq_api_key_here
Get your free Groq API key at: https://console.groq.com

### 5. Run the backend
```bash
python app.py
```

### 6. Run the frontend (new terminal)
```bash
streamlit run frontend.py
```

### 7. Open in browser
http://localhost:8501

---

## 📁 Project Structure
NyayaBot/
├── app.py              # FastAPI backend — REST API endpoints
├── frontend.py         # Streamlit UI — what users see
├── rag_pipeline.py     # Core AI pipeline — scrape + LLM
├── indiankanoon.py     # Playwright scraper for IndiaKanoon
├── data_loader.py      # Legal data utilities
├── requirements.txt    # All dependencies
└── .env                # API keys (not committed)

---

## 🔍 Why This Is Different From Existing Solutions

| Solution | Problem |
|---|---|
| IndiaKanoon.org | Raw court judgments — unreadable for normal people |
| ChatGPT | Not trained on Indian law — gives vague answers |
| Google Search | Not structured — no plain English explanation |
| Lawyers | Expensive — ₹2000–5000 for basic questions |
| **NyayaBot** | ✅ Real Indian court data + Plain English explanation — Free |

---

## ⚙️ Key Technical Decisions

**Why Playwright over requests+BeautifulSoup?**
IndiaKanoon uses bot detection that blocks simple HTTP scrapers. Playwright launches a real headless Chromium browser, making requests indistinguishable from a real user.

**Why Groq over OpenAI?**
Groq offers free inference for LLaMA 3.3 70B with extremely low latency — perfect for real-time legal Q&A without API costs.

**Why FastAPI over Flask?**
FastAPI provides automatic API documentation, async support, and Pydantic validation — production-ready out of the box.

---

## 🔮 Future Roadmap

- [ ] Hindi language support
- [ ] Voice input for accessibility
- [ ] WhatsApp bot integration (most Indians use WhatsApp)
- [ ] State-specific laws (each state has different Rent Control Acts)
- [ ] Lawyer directory integration for paid consultations

---

## ⚠️ Disclaimer

NyayaBot provides general legal information only based on publicly available court data. It is not a substitute for professional legal advice. Always consult a qualified lawyer for advice specific to your situation.

---

## 👨‍💻 Built By

Built as a portfolio project to solve a real problem — 90% of Indians have no access to affordable legal guidance.

**Tech:** Python · FastAPI · LangChain · Groq · Playwright · Streamlit
