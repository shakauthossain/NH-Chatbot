# 🧠 Notionhive AI Chatbot

A production-ready FastAPI-based intelligent FAQ chatbot powered by Google Gemini AI, designed to answer questions about Notionhive's services and offerings from [notionhive.com](https://notionhive.com).

---

## 🚀 Features

* **Semantic Search** - TF-IDF vector search for relevant FAQ retrieval
* **Google Gemini AI** - gemini-2.5-flash-lite for accurate, context-aware responses
* **Intelligent Intent Detection** - Keyword-first approach reduces API costs by ~80%
* **Session Management** - Redis with in-memory fallback for reliability
* **Google Calendar Integration** - Schedule meetings with automatic Meet links
* **Telegram Bot** - Agent communication system for human handoff
* **RESTful API** - Clean, versioned API architecture
* **Industry-Standard Structure** - Proper separation of concerns for maintainability

---

## 📁 Project Structure

```
backend/
├── app/
│   ├── api/                    # API layer
│   │   ├── v1/
│   │   │   ├── routes/         # Route handlers
│   │   │   │   ├── chat.py     # Chat endpoints
│   │   │   │   ├── faq.py      # FAQ management
│   │   │   │   ├── calendar.py # Google Calendar
│   │   │   │   ├── telegram.py # Telegram integration
│   │   │   │   └── auth.py     # Authentication
│   │   │   └── endpoints.py    # Route aggregation
│   │   └── deps.py             # Dependencies
│   ├── core/                   # Core functionality
│   │   ├── config.py           # Settings management
│   │   └── constants.py        # App constants
│   ├── models/                 # Pydantic models
│   │   ├── chat.py
│   │   ├── faq.py
│   │   ├── calendar.py
│   │   └── telegram.py
│   ├── services/               # Business logic
│   │   ├── ai_service.py       # Gemini AI
│   │   ├── session_service.py  # Session management
│   │   ├── faq_service.py      # FAQ operations
│   │   ├── calendar_service.py # Google Calendar
│   │   └── telegram_service.py # Telegram bot
│   ├── db/                     # Database layer
│   │   ├── vector_store.py     # TF-IDF search
│   │   ├── redis_client.py     # Redis connection
│   │   └── csv_handler.py      # CSV operations
│   ├── utils/                  # Utilities
│   │   ├── intent_detector.py  # Intent detection
│   │   ├── prompt_builder.py   # Prompt engineering
│   │   └── helpers.py          # General helpers
│   ├── data/                   # Static data
│   │   ├── faqs.csv
│   │   └── services_faq.csv
│   └── main.py                 # FastAPI app
├── tests/                      # Test suite
├── .env                        # Environment variables
├── Dockerfile
├── docker-compose.yaml
└── requirements.txt
```

---

## 🍞 Requirements

* Python 3.9+
* Google API Key for Gemini
* Redis (optional, falls back to in-memory)
* Google OAuth credentials (for Calendar)
* Telegram Bot Token (optional)

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Setup

Create a `.env` file:

```env
# Google Gemini AI
GOOGLE_API_KEY=your_google_api_key_here

# Google OAuth & Calendar
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
REDIRECT_URI=http://localhost:8000/auth/callback
GOOGLE_ACCESS_TOKEN=your_access_token
GOOGLE_REFRESH_TOKEN=your_refresh_token

# Telegram (optional)
TELEGRAM_BOT_TOKEN=your_bot_token
AGENT_CHAT_ID=your_chat_id

# Redis (optional)
REDIS_URL=your_redis_url
```

---

## 💠 Usage

### Local Development

```bash
uvicorn app.main:app --reload
```

### Docker Deployment

```bash
# Build and run
docker compose up -d

# View logs
docker compose logs -f

# Stop
docker compose down
```

---

## 📌 API Endpoints

### Chat
* `GET /` - Health check
* `POST /ask` - Ask a question
* `POST /end-agent-session/{user_id}` - End session
* `POST /request-callback` - Request callback

### FAQ Management
* `POST /add_faq` - Add single FAQ
* `POST /upload_faqs_csv` - Bulk upload
* `DELETE /delete_faq` - Delete by content
* `DELETE /deleted/{faq_id}` - Delete by ID
* `DELETE /delete/deleteall` - Delete all
* `GET /get_faqs` - List all FAQs
* `POST /retrain` - Reload vector DB

### Google Calendar
* `GET /google-calendar/freebusy` - Check availability
* `POST /google-calendar/schedule` - Schedule meeting

### Telegram
* `POST /telegram/webhook` - Webhook handler
* `GET /telegram/reply/{user_id}` - Get agent reply
* `GET /telegram/test` - Test message
* `GET /telegram/health` - Bot status

### Authentication
* `GET /auth/login` - OAuth login
* `GET /auth/callback` - OAuth callback

---

## 🤖 Chatbot Behavior

**NH Buddy** is Notionhive's AI Assistant that:
* Introduces itself once on first greeting
* Answers based on FAQs and notionhive.com content
* Uses witty, professional, friendly tone
* Formats responses with markdown
* Provides clickable contact links
* Never fabricates information

---

## 🏗️ Architecture Highlights

### Separation of Concerns
* **Routes** - HTTP request/response handling only
* **Services** - Business logic and external integrations
* **Models** - Data validation with Pydantic
* **DB Layer** - Data access and storage
* **Utils** - Reusable helper functions

### Key Design Decisions
* **Keyword-first intent detection** - 80% cost reduction
* **TF-IDF over ChromaDB** - 75% smaller Docker image
* **Redis with fallback** - Reliability without hard dependency
* **Versioned API** - Easy to add v2 endpoints

---

## 🔧 Configuration

All settings are managed in `app/core/config.py` using Pydantic Settings:
* Type-safe environment variables
* Cached settings instance
* Centralized configuration

Constants are in `app/core/constants.py`:
* Service categories
* Intent keywords
* Contact information
* Default values

---

## 🧪 Testing

```bash
# Run tests
pytest tests/

# Run specific test file
pytest tests/test_services/test_faq_service.py
```

---

## 📈 Optimization Notes

**Image Size Reduction:**
* Before: ~3.5GB (with PyTorch, ChromaDB, LangChain)
* After: ~500-700MB (with scikit-learn TF-IDF)
* Reduction: ~75-80% smaller

**API Cost Reduction:**
* Keyword-first intent detection
* AI fallback only for complex queries
* ~80% reduction in AI API calls

---

## 🔐 Security

* Non-root container user
* File permission restrictions
* Environment-based secrets
* CORS configuration (restrict in production)

---

## 👨‍💼 Credits

Developed by the Notionhive AI team.

**Contact:**
* Phone: [+880 140 447 4990](tel:+8801404474990)
* Email: [hello@notionhive.com](mailto:hello@notionhive.com)
* Website: [notionhive.com](https://notionhive.com)
