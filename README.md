# 🚀 Self-Healing Web Automation Agent

An intelligent web automation system that extracts structured data from dynamic websites and automatically adapts to UI changes.

---

## 🔥 Features

- 🌐 Browser automation using Playwright
- 🧠 Natural language instruction parsing
- 📊 Intelligent data extraction (pattern-based)
- 🔄 Self-healing mechanism (multi-strategy fallback)
- 📈 Selector scoring & learning system
- 🧬 DOM change detection
- ⚡ FastAPI-based API service

---

## 🧠 Architecture

API → Agent Controller → Modules


Modules:
- Scraper (Playwright)
- Parser (Instruction understanding)
- Extractor (DOM → JSON)
- Healer (fallback + scoring)
- DOM Diff (change detection)

---

## 📡 API Usage

### Endpoint:

GET /extract

#Example: http://127.0.0.1:8000/extract?url=https://books.toscrape.com/&instruction=extract%20all%20prices


### Response:
```json
{
  "status": "success",
  "strategy_used": "primary",
  "dom_change": {...},
  "count": 20,
  "data": [...]
}
```

### Installation
```
git clone <your-repo>
cd self_healing_agent

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
playwright install
```

### Run

```
uvicorn api.main:app --reload
```

Then open: http://127.0.0.1:8000/docs

### Example Instructions:

- extract all prices
- get product titles
- extract ratings

## Future Improvements

- Persistent selector memory (DB)
- Structured product extraction
- Browser pooling
- LLM-based instruction parsing
- Dashboard UI

## Author

# Aditya Pratap Singh