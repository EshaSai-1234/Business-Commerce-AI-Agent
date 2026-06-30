# Business Commerce AI Agent

An autonomous multi-agent AI co-founder for business — built with Streamlit. Helps small sellers and entrepreneurs with dashboards, pricing, marketing, finance, customer support, business Q&A, and government schemes.

**No external APIs required.** All intelligence runs locally using keyword matching, fuzzy search (rapidfuzz), and a built-in knowledge base.

---

## Features

### Multilingual UI
The entire interface switches when you change language:

- English
- Hindi
- Telugu
- Tamil
- Kannada

### Speech recognition
Use the **Speak** button on chat agents. Powered by the browser Web Speech API (works best in Chrome or Edge).

### 9 specialized agents

| Agent | Description |
|-------|-------------|
| **Dashboard** | Seller metrics, CSV upload, sales charts |
| **Product Agent** | Generate product listings and descriptions |
| **Pricing Agent** | Calculate selling price from cost, shipping, and margin |
| **Inventory Agent** | Forecast days of stock remaining |
| **Marketing Agent** | Create festival campaign copy |
| **Finance Agent** | Profit and margin analysis |
| **Customer Support Agent** | Auto-reply to order, refund, cancel, payment queries |
| **General AI Assistant** | Business, finance, GST, startup, and tech Q&A |
| **Government Schemes Agent** | Mudra, PMEGP, Udyam, Startup India, CGTMSE, and more |

---

## Requirements

- Python 3.9+
- A modern browser (Chrome/Edge recommended for speech)

---

## Installation

1. Clone or download this project.

2. Open a terminal in the project folder:

```bash
cd "Business AI Agent"
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the app

```bash
python -m streamlit run App.py
```

Then open the URL shown in the terminal (usually **http://localhost:8501**).

> On Windows, if `streamlit` is not recognized, always use `python -m streamlit run App.py`.

---

## Project structure

```
Business AI Agent/
├── App.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## Usage tips

### Change language
Use the **Language** dropdown in the sidebar. All labels, buttons, and agent names update instantly.

### Customer Support Agent
- Enter customer name, order ID, and query
- Select customer mood (Normal, Angry, Urgent)
- Supports multilingual queries for order, refund, cancel, and payment

### General AI Assistant
Ask about profit, revenue, marketing, GST, startups, AI, technology, and more. Supports basic math (e.g. `50000 - 30000`).

### Government Schemes Agent
Example questions:
- "What is Mudra loan?"
- "Udyam registration benefits"
- "PMEGP subsidy"
- "Startup India tax benefits"

---

## Government schemes covered

- Pradhan Mantri Mudra Yojana (PMMY)
- PMEGP
- Stand-Up India
- Udyam / MSME Registration
- Startup India
- CGTMSE
- MSME Samadhaan
- Export benefits (RoDTEP, EPCG)
- PMFME
- CLCSS

---

## Tech stack

| Library | Purpose |
|---------|---------|
| [Streamlit](https://streamlit.io) | Web UI |
| [pandas](https://pandas.pydata.org) | Data handling and charts |
| [rapidfuzz](https://github.com/rapidfuzz/RapidFuzz) | Fuzzy keyword matching |
| [streamlit-javascript](https://pypi.org/project/streamlit-javascript/) | Browser speech recognition |

---

## License

This project is provided as-is for learning and business use.
