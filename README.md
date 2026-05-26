# 📚 AI-Powered Reading List Dashboard

An intelligent full-stack reading tracker that combines analytics, AI-powered insights, Open Library integration, annual reading goals, and Spotify Wrapped-style reading summaries.

Built with **FastAPI + Next.js + TypeScript + SQLite + Multi-LLM orchestration**.

---

# ✨ Features

## 📖 Reading Management
- Add books manually or import from Open Library
- Track reading status:
  - Want to Read
  - Currently Reading
  - Finished
  - Abandoned
- Ratings, reviews, rereads
- Reading speed tracking
- Reading history timeline

---

## 📊 Advanced Analytics
- Reading streak calculation
- Monthly reading charts
- Reading speed trends
- Genre diversity scoring
- Author diversity analysis
- Nationality diversity tracking
- Rating distribution charts
- Goal progress projection
- GitHub-style reading heatmap

---

## 🤖 AI Features
- Mood-based book recommendations
- Natural language Q&A about your reading habits
- AI-generated annual Reading Wrapped
- PDF export of Wrapped summary
- Multi-provider LLM fallback system

---

## 🔄 Multi-LLM Fallback Chain

The platform automatically falls back between providers if one fails or gets rate-limited:

```text
Groq → OpenRouter → Gemini → OpenAI
Features
Retry on 429 rate limits
User-configurable preferred provider
Encrypted per-user API keys
Async provider orchestration
🏗️ Tech Stack
Backend
FastAPI
SQLAlchemy 2.0
SQLite
JWT Authentication
Passlib + bcrypt
Fernet Encryption
Pandas
NumPy
ReportLab
HTTPX
Frontend
Next.js 16
React 19
TypeScript
Tailwind CSS 4
Zustand
Axios
Recharts
Framer Motion
Lucide React
📂 Project Structure
reading-list-dashboard/
│
├── backend/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── requirements.txt
│   ├── main.py
│   └── database.py
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   ├── hooks/
│   │   └── lib/
│   │
│   ├── package.json
│   └── next.config.ts
│
└── reading_dashboard.db
🔐 Authentication & RBAC
User Role
Manage own books
Reading analytics
AI insights
Reading Wrapped
Provider settings
Admin Role
Platform statistics
User management
Activate/deactivate users
📈 Analytics Engine
Included Metrics
Books completed
Pages read
Average rating
Weekly reading streak
Monthly reading volume
Reading speed trend
Genre entropy score
Author diversity
Goal projection
Technologies Used
Pandas resampling
NumPy linear regression
Shannon entropy normalization
Sliding window speed averages
🌍 Open Library Integration

Books are fetched directly from the Open Library API.

Features
LRU cache
1-hour TTL
Cover image generation
ISBN extraction
Author + publication metadata
🔒 Security Features
JWT authentication
Password hashing with bcrypt
Encrypted API keys using Fernet
Protected admin routes
Token refresh flow
Automatic logout on expired sessions
🚀 Getting Started
1️⃣ Clone Repository
git clone https://github.com/your-username/reading-list-dashboard.git
cd reading-list-dashboard
2️⃣ Backend Setup
Create Virtual Environment
python -m venv backend/.venv
Activate Virtual Environment
Windows
backend\.venv\Scripts\activate
Linux / Mac
source backend/.venv/bin/activate
Install Dependencies
cd backend
pip install -r requirements.txt

If bcrypt causes compatibility issues:

pip install bcrypt==4.0.1
3️⃣ Backend Environment Variables

Create:

backend/.env

Add:

SECRET_KEY=your-secret-key
ALGORITHM=HS256
DATABASE_URL=sqlite:///./reading_dashboard.db

FERNET_KEY=

GROQ_API_KEY=
OPENROUTER_API_KEY=
OPENAI_API_KEY=
GEMINI_API_KEY=

GROQ_MODEL=llama-3.3-70b-versatile
OPENROUTER_MODEL=meta-llama/llama-3-70b-instruct:free
OPENAI_MODEL=gpt-4o-mini
GEMINI_MODEL=gemini-2.0-flash
4️⃣ Run Backend
uvicorn main:app --reload --port 8002

Backend:

http://localhost:8002

Swagger Docs:

http://localhost:8002/docs
5️⃣ Frontend Setup
cd frontend
npm install
6️⃣ Frontend Environment Variables

Create:

frontend/.env.local

Add:

NEXT_PUBLIC_API_URL=http://localhost:8002
7️⃣ Run Frontend
npm run dev

Frontend:

http://localhost:3000
👤 Demo Accounts
Regular User
Field	Value
Email	zara.khan@readtracker.com
Password	ReadPakistan@2025

Includes:

21 seeded books
Reading analytics
Wrapped data
Heatmaps
Ratings
Diversity charts
Admin User
Field	Value
Email	admin@readtracker.com
Password	Admin@ReadTracker25

Includes:

Admin dashboard
User management
Platform statistics
📊 API Endpoints
Authentication
POST /auth/register
POST /auth/login
POST /auth/refresh
GET /auth/me
Books
POST /books
GET /books
PUT /books/{id}
DELETE /books/{id}
Analytics
GET /analytics/overview
GET /analytics/monthly
GET /analytics/diversity
GET /analytics/speed
GET /analytics/ratings
AI Insights
POST /insights/recommend
POST /insights/qa
POST /insights/wrapped/{year}
Export
GET /export/wrapped/{year}
🧠 AI Recommendation Flow
User Mood
    ↓
Reading Summary Builder
    ↓
LLM Prompt Construction
    ↓
Groq → OpenRouter → Gemini → OpenAI
    ↓
Structured Recommendation JSON
    ↓
Frontend Recommendation Cards
📄 Reading Wrapped PDF

Generated using:

ReportLab
AI narrative generation
Reading analytics aggregation

Includes:

Stats summary
Diversity insights
Speed highlights
Goal progress
AI-generated narrative
🎨 Design System
Token	Value
Primary	#8B4513
Accent	#F59E0B
Background	#FEFCE8
Dark	#1E293B
Font	Inter
📌 Future Improvements
Social reading feed
Friend recommendations
OCR quote extraction
Audiobook tracking
Reading challenges
Mobile app
Offline sync
Recommendation fine-tuning
🛠️ Built With
FastAPI
Next.js
TypeScript
SQLite
SQLAlchemy
Tailwind CSS
Pandas
NumPy
ReportLab
Open Library API
Groq
Gemini
OpenAI
OpenRouter
📜 License

MIT License

👨‍💻 Author

Developed by Zahid Rasheed

If you found this project useful, consider giving it a ⭐ on GitHub.