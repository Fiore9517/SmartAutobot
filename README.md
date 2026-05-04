# 🤖 Smart Autobot

A Python automation API built with **FastAPI** — integrates WhatsApp Business API, OpenAI GPT and data processing utilities into a clean set of REST endpoints and a CLI tool.

Built to automate real-world tasks for small businesses: reservation management, smart customer replies, sentiment analysis and CSV reporting.

---

## ✨ Features

| Module | What it does |
|--------|-------------|
| 📱 **WhatsApp** | Send messages, reservation confirmations, receive & parse webhooks |
| 🤖 **AI (GPT-4o-mini)** | Smart replies, text summarization, sentiment analysis, reservation extraction from natural language |
| 📊 **Data** | CSV statistical reports, JSON↔CSV conversion, batch file operations |
| 🖥️ **CLI** | Run any task interactively from the terminal without starting the server |

---

## 🚀 Quick Start

```bash
# 1. Clone and enter the repo
git clone https://github.com/fiorenzoCH/smart-autobot.git
cd smart-autobot

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# → edit .env with your API keys

# 5a. Start the API server
uvicorn main:app --reload --port 8000
# → interactive docs at http://127.0.0.1:8000/docs

# 5b. Or use the CLI directly
python cli.py
```

---

## 📡 API Endpoints

### WhatsApp
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/webhook/whatsapp` | Webhook verification (Meta) |
| `POST` | `/webhook/whatsapp` | Receive incoming messages |
| `POST` | `/whatsapp/send` | Send a text message |
| `POST` | `/whatsapp/reservation` | Send reservation confirmation |

### AI
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/ai/reply` | Generate smart customer reply |
| `POST` | `/ai/summarize` | Summarize a block of text |
| `POST` | `/ai/sentiment` | Sentiment analysis on reviews |
| `POST` | `/ai/extract-reservation` | Extract reservation from natural language |

### Data
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/data/csv-report` | Statistical report from CSV file |

---

## 💡 Usage Examples

**Extract a reservation from a WhatsApp message:**
```bash
curl -X POST http://localhost:8000/ai/extract-reservation \
  -H "Content-Type: application/json" \
  -d '{"message": "Ciao, vorrei prenotare un tavolo per 4 persone venerdì 9 maggio alle 20:30, grazie!"}'
```
```json
{
  "name": null,
  "date": "09/05/2025",
  "time": "20:30",
  "guests": 4,
  "notes": null
}
```

**Analyze sentiment of customer reviews:**
```bash
curl -X POST http://localhost:8000/ai/sentiment \
  -H "Content-Type: application/json" \
  -d '{"reviews": ["Ottimo servizio!", "Tempi di attesa lunghi", "Cibo eccellente, tornerò"]}'
```
```json
{
  "positive": 2,
  "negative": 1,
  "neutral": 0,
  "summary": "Most reviews are positive, praising food and service. One complaint about waiting times."
}
```

---

## 🏗️ Project Structure

```
smart-autobot/
├── main.py              ← FastAPI app (all routes)
├── cli.py               ← Interactive CLI
├── config.py            ← Environment config
├── tasks/
│   ├── whatsapp.py      ← WhatsApp Business API integration
│   ├── ai_tasks.py      ← OpenAI GPT tasks
│   └── data_tasks.py    ← CSV/JSON/file automation
├── .env.example         ← Environment variable template
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| API Framework | FastAPI + Uvicorn |
| AI | OpenAI API (GPT-4o-mini) |
| Messaging | WhatsApp Business API (Meta) |
| HTTP Client | httpx |
| Config | python-dotenv |
| Validation | Pydantic v2 |

---

## 👤 Author

**Fiorenzo Chieti** — Python & FastAPI developer, automation specialist
[LinkedIn](https://linkedin.com/in/fiorenzo-chieti) · [GitHub](https://github.com/fiorenzoCH)

---

## 📄 License

MIT — free to use and modify.
