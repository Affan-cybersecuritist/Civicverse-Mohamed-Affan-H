# CivicVerse 🏙️

**Revolutionary 3D Spatial Platform for Community Issue Reporting and Autonomous Agent Tracking**

A hyper-premium, AI-powered civic intelligence platform built for the Google Cloud Hackathon 2026. CivicVerse leverages cutting-edge technologies including Gemini 1.5 AI agents, React Three Fiber for 3D visualization, and a unified monorepo architecture.

## 🚀 Tech Stack

### Frontend
- **Next.js 14** (App Router) - React framework
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling
- **React Three Fiber** - 3D rendering in React
- **@react-three/drei** - Three.js helpers for R3F
- **Framer Motion** - Smooth animations
- **Lucide React** - Beautiful icons

### Backend
- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation
- **Google GenAI SDK** - Gemini 1.5 integration
- **NumPy** - Numerical computing

### AI Agents
- **Multimodal Ingestion Agent** (Gemini 1.5 Flash) - Image/video analysis
- **Impact & Predictive Routing Agent** (Gemini 1.5 Pro) - Impact calculation

## 🏗️ Architecture

### Unified Monorepo
Single Next.js project wrapping a local Python FastAPI backend under `/api`, managed simultaneously using `concurrently`.

### API Proxy
Next.js rewrites route `/api/:path*` requests to `http://127.0.0.1:8000/api/:path*` for seamless integration.

## 📦 Installation

### Prerequisites
- Node.js 18+
- Python 3.12+
- npm or yarn

### Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd CivicVerse
```

2. **Install Node.js dependencies**
```bash
npm install
```

3. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
Create a `.env` file:
```env
GOOGLE_AI_API_KEY=your_google_ai_api_key_here
```

5. **Start the development server**
```bash
npm run dev
```

This will start both Next.js (port 3000) and FastAPI (port 8000) simultaneously.

## 🎯 Features

### 3D Spatial Visualization
- Interactive neon city matrix with floating report orbs
- Color-coded severity states (Red=Critical, Yellow=Active, Green=Resolved)
- Real-time spatial data streaming
- Glassmorphic detail summaries on hover

### AI-Powered Analysis
- Multimodal image/video ingestion
- Automated fault categorization
- Impact score calculation
- Predictive routing with execution recipes
- Duplicate detection and suppression

### Dashboard
- Real-time telemetry statistics
- System health monitoring
- Recent activity feed
- Multi-modal complaint submission forms

## 🐳 Docker Deployment

### Build the image
```bash
docker build -t civicverse .
```

### Run the container
```bash
docker run -p 8080:8080 -p 8000:8000 civicverse
```

### Google Cloud Run Deployment
```bash
gcloud run deploy civicverse --platform managed
```

## 📁 Project Structure

```
CivicVerse/
├── frontend/                 # Next.js frontend application
│   ├── app/
│   ├── components/
│   ├── package.json
│   ├── package-lock.json
│   ├── node_modules/
│   ├── next.config.js
│   ├── next-env.d.ts
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   └── postcss.config.js
├── backend/                  # FastAPI Python backend
│   ├── api/
│   │   ├── __init__.py
│   │   ├── index.py
│   │   └── agents/
│   │       └── orchestrator.py
│   └── requirements.txt
├── desktop/                  # Electron desktop wrapper
│   └── electron/
│       ├── main.js
│       └── preload.js
├── Dockerfile                # Multi-stage Docker build
├── .gitignore
├── .env.example
└── README.md
```

## 🔧 API Endpoints

### POST /api/v1/report/analyze
Analyzes community issue reports using multi-agent AI pipeline.

### GET /api/v1/report/spatial-stream
Streams dynamic geographic coordinate datasets for 3D visualization.

### GET /api/v1/reports
Retrieves paginated list of reports with optional filtering.

### POST /api/v1/report/{report_id}/status
Updates the status of a specific report.

## 🎨 Design System

**Theme:** Cyberpunk Dark Theme
- **Primary Color:** Electric Cyan (#00f0ff)
- **Secondary Color:** Deep Purple (#8b5cf6)
- **Background:** Dark (#0a0a0f)
- **Accent:** Neon gradients

## 🤝 Contributing

This project was built for the Google Cloud Hackathon 2026. Contributions are welcome!

## 📄 License

MIT License - Feel free to use this project for your own civic tech initiatives.

## 🏆 Hackathon Submission

Built for Google Cloud Hackathon 2026 (June 29th, 2:00 PM deadline)

**Evaluation Matrix Focus:**
- Agentic Depth (20%)
- Problem Solving (20%)
- Innovation (20%)
- Google Tech Usage (15%)

---

**Powered by Gemini 1.5 • Built with Next.js & FastAPI • Deployed on Google Cloud**
