# Course AI Assistant

A premium AI-powered course material assistant built with FastAPI, Chroma DB, and NVIDIA's LLM APIs. Features a beautiful, modern frontend with glassmorphism design and real-time RAG (Retrieval-Augmented Generation) capabilities.

![Design](https://img.shields.io/badge/Design-Glassmorphism-blue)
![Backend](https://img.shields.io/badge/Backend-FastAPI-green)
![Database](https://img.shields.io/badge/Database-ChromaDB-orange)
![Frontend](https://img.shields.io/badge/Frontend-Vanilla%20JS-yellow)

---

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Setup & Installation](#setup--installation)
- [Environment Configuration](#environment-configuration)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Design System](#design-system)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

### Core Functionality
- **RAG Pipeline**: Retrieve relevant course material and generate contextual answers
- **Multi-format Support**: PDF, DOCX, PPTX, and TXT documents
- **Intelligent Chunking**: Optimized text splitting with overlap
- **Source Attribution**: Automatic citation of source materials
- **Chat History**: Persistent conversation tracking

### User Interface
- **Modern Design**: Glassmorphism with smooth animations
- **Dark/Light Mode**: Theme switching with persistence
- **Responsive Layout**: Mobile-friendly interface
- **Real-time Status**: Connection and system health indicators
- **Markdown Support**: Rich text rendering with syntax highlighting
- **Action Buttons**: Copy, regenerate, like/dislike responses
- **Loading States**: Animated step-by-step progress indicators

### Settings & Customization
- **Temperature Control**: Adjust response creativity
- **Token Limits**: Configure response length
- **Clear History**: One-click chat history clearing
- **Keyboard Shortcuts**: Shift+Enter for multiline, Enter to send

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  Frontend (HTML/CSS/JS)                 │
│         Glassmorphism UI • Dark Mode • Responsive       │
└──────────────────┬──────────────────────────────────────┘
                   │ HTTP/REST
                   ▼
┌─────────────────────────────────────────────────────────┐
│              FastAPI Backend (server.py)                │
│         Health Check • Status • Chat Endpoint           │
└──────────┬──────────────────────────┬──────────────────┘
           │                          │
           ▼                          ▼
    ┌─────────────┐          ┌────────────────┐
    │  ChromaDB   │          │  NVIDIA NIM    │
    │  (Knowledge │          │  Embeddings &  │
    │   Base)     │          │  Chat APIs     │
    └─────────────┘          └────────────────┘
```

---

## 📦 Prerequisites

### System Requirements
- Python 3.8+
- Node.js (optional, for development)
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Python Dependencies
```
fastapi==0.104.0
uvicorn==0.24.0
chromadb==0.4.0
requests==2.31.0
python-dotenv==1.0.0
pypdf==3.17.0
python-docx==0.8.11
python-pptx==0.6.21
```

### API Requirements
- NVIDIA API Key (for embeddings and chat)
- Get it from: https://integrate.api.nvidia.com/

---

## 🚀 Setup & Installation

### 1. Clone and Navigate
```bash
cd /path/to/Course
```

### 2. Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install fastapi uvicorn chromadb requests python-dotenv pypdf python-docx python-pptx
```

### 4. Build Knowledge Base (if needed)
```bash
# Place course materials in ~/Desktop/CourseMaterials/
# Organize by subject folder:
# ~/Desktop/CourseMaterials/
# ├── Mathematics/
# │   ├── chapter1.pdf
# │   └── notes.docx
# └── Physics/
#     └── syllabus.pdf

# Run build script
python build.py
```

---

## 🔑 Environment Configuration

### Set NVIDIA API Key
```bash
# Linux/macOS
export NVIDIA_API_KEY="your-api-key-here"

# Windows (PowerShell)
$env:NVIDIA_API_KEY = "your-api-key-here"

# Or create .env file (optional)
echo "NVIDIA_API_KEY=your-api-key-here" > .env
```

### Verify Configuration
```bash
# Test the connection
python -c "from ask_bot import embed_query; print('API configured correctly')"
```

---

## ▶️ Running the Application

### 1. Start the Backend Server
```bash
# From the project root directory
python server.py

# Expected output:
# INFO:     Uvicorn running on http://0.0.0.0:8000
# INFO:     Application startup complete
```

### 2. Open Frontend
```bash
# Open in browser
http://localhost:8000/
# Or open index.html directly if using file:// protocol
# (Note: Some features may not work with file:// protocol)
```

### 3. Start Using
- The landing screen will appear when you open the app
- Click on suggestion cards or type a question
- Sources will appear below each answer
- Chat history is saved automatically

---

## 📡 API Documentation

### Health Check
```bash
GET /health
```
Response:
```json
{
  "status": "healthy",
  "database": "healthy",
  "api": "healthy"
}
```

### System Status
```bash
GET /status
```
Response:
```json
{
  "status": "ready",
  "documents_indexed": 42,
  "model": "meta/llama-3.1-8b-instruct",
  "embedding_model": "nvidia/nv-embedqa-e5-v5"
}
```

### Chat Endpoint
```bash
POST /chat
Content-Type: application/json

{
  "question": "What is photosynthesis?",
  "top_k": 4
}
```

Response:
```json
{
  "answer": "Photosynthesis is the process by which plants...",
  "sources": ["biology_chapter_3.pdf", "notes.docx"],
  "status": "success"
}
```

### Error Response
```json
{
  "status": "error",
  "detail": "Error message here",
  "status_code": 400
}
```

---

## 📁 Project Structure

```
Course/
├── README.md                 # This file
├── server.py                 # FastAPI application
├── ask_bot.py               # Chat logic (DO NOT MODIFY)
├── build.py                 # Knowledge base builder (DO NOT MODIFY)
├── index.html               # Main HTML
├── style.css                # Styling (glassmorphism theme)
├── script.js                # JavaScript (UI & logic)
├── chroma.sqlite3           # ChromaDB database
├── course_kb/               # Knowledge base storage
│   └── ...
├── assets/
│   └── logo.svg             # Application logo
└── venv/                    # Python virtual environment
```

---

## 🎨 Design System

### Color Palette
- **Primary**: `#6C63FF` (Purple)
- **Secondary**: `#00D4FF` (Cyan)
- **Dark BG**: `#0a0e27`
- **Secondary BG**: `#1a1f3a`
- **Text Primary**: `#ffffff`
- **Text Secondary**: `#b0b8d4`

### Key Design Features
- **Glassmorphism**: Frosted glass effect with backdrop blur
- **Smooth Animations**: 150-500ms transitions
- **Rounded Corners**: 8-24px border radius
- **Soft Shadows**: Multiple shadow layers
- **Responsive Grid**: Adapts to all screen sizes
- **Accessible**: WCAG compliant color contrast

### Typography
- **Font Family**: System fonts (SF Pro Display, Segoe UI, Roboto)
- **Headings**: 600-700 weight
- **Body**: 400 weight
- **Code**: Monaco / Courier New

---

## 🔧 Troubleshooting

### Backend Won't Start
```bash
# Check if port 8000 is in use
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Use a different port
python -c "import uvicorn; uvicorn.run('server:app', host='0.0.0.0', port=8001)"
```

### "API Connection Failed"
```bash
# Verify NVIDIA API key
echo $NVIDIA_API_KEY  # Linux/macOS
echo %NVIDIA_API_KEY%  # Windows

# Test API connection
curl -H "Authorization: Bearer $NVIDIA_API_KEY" \
  https://integrate.api.nvidia.com/v1/embeddings
```

### ChromaDB Not Found
```bash
# Rebuild database
python build.py

# Check database location
ls -la course_kb/  # Linux/macOS
dir course_kb\     # Windows
```

### Frontend Not Loading
```bash
# Use a local server instead of file:// protocol
python -m http.server 8001

# Then open http://localhost:8001
```

### CORS Issues
- CORS is enabled for all origins in server.py
- If still having issues, check browser console for specific errors

### Slow Responses
- Check NVIDIA API status: https://status.nvidia.com
- Verify internet connection
- Reduce `top_k` parameter (default: 4)
- Check knowledge base size with `/status` endpoint

---

## 📚 Usage Examples

### Ask About Course Material
```
"Explain the concept of derivatives"
"Summarize chapter 5"
"What are the key points about photosynthesis?"
```

### Generate Study Aids
```
"Generate MCQs about calculus"
"Create short notes on quantum mechanics"
"What are important viva questions?"
```

### Research & Analysis
```
"Compare the two theories discussed"
"What's the relationship between concepts X and Y?"
"Explain this formula in simple terms"
```

---

## 🔒 Security Considerations

- NVIDIA API key is stored in environment variables (not in code)
- All API communication is HTTPS
- Chat history is stored locally in browser storage
- No personal data is sent to external services except:
  - Questions/answers to NVIDIA API
  - This is necessary for the RAG pipeline

---

## 📈 Performance Optimization

### Backend
- Embeddings are cached in ChromaDB
- Responses are cached where appropriate
- API timeouts: 30s for embeddings, 60s for chat

### Frontend
- Lazy loading of modals
- Virtual scrolling for long conversations (can be added)
- Debounced API calls
- Efficient CSS animations (GPU-accelerated)

---

## 🤝 Contributing

To add features or fix bugs:

1. Don't modify `build.py` or the ChromaDB structure
2. Keep RAG logic in `ask_bot.py` separate
3. Use the established code style
4. Test thoroughly before deployment

---

## 📝 License

This project is for educational purposes.

---

## 🆘 Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify API key configuration
3. Check browser console for errors
4. Ensure backend is running and accessible

---

## 🚀 Deployment

### Production Deployment
```bash
# Use production ASGI server
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker server:app

# Or with better worker count
gunicorn -w $(nproc) -k uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 server:app
```

### Docker Support (Optional)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
ENV NVIDIA_API_KEY=${NVIDIA_API_KEY}
CMD ["gunicorn", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "server:app"]
```

---

**Last Updated**: July 2026
**Version**: 1.0.0