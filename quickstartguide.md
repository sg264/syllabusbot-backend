# Quick Start Guide

Get the Course AI Assistant running in 5 minutes.

## Prerequisites
- Python 3.8+
- NVIDIA API Key (get it from https://integrate.api.nvidia.com/)

## 1️⃣ Setup (2 minutes)

```bash
# Navigate to project
cd /path/to/Course

# Create virtual environment
python -m venv venv

# Activate it
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 2️⃣ Configure API (1 minute)

```bash
# Set your NVIDIA API key
# macOS/Linux:
export NVIDIA_API_KEY="your-api-key-here"

# Windows (PowerShell):
$env:NVIDIA_API_KEY = "your-api-key-here"
```

## 3️⃣ Start Backend (1 minute)

```bash
# From project root
python server.py

# You'll see:
# INFO:     Uvicorn running on http://0.0.0.0:8000
```

## 4️⃣ Open Frontend (1 minute)

Open your browser and go to:
```
http://localhost:8000
```

**That's it! Start asking questions.**

---

## 🎯 Next Steps

### Build Knowledge Base (Optional)
If you want to add course materials:

1. Create folder: `~/Desktop/CourseMaterials/`
2. Organize files by subject:
   ```
   ~/Desktop/CourseMaterials/
   ├── Mathematics/
   │   ├── chapter1.pdf
   │   └── notes.docx
   └── Physics/
       └── syllabus.pdf
   ```
3. Run: `python build.py`
4. Restart the backend

### Troubleshooting

**"Connection failed"**
- Make sure backend is running: `python server.py`
- Check NVIDIA API key is set: `echo $NVIDIA_API_KEY`

**"No documents found"**
- Run: `python build.py`
- Check database: `ls -la course_kb/`

**"Port 8000 in use"**
- Use different port:
  ```bash
  python -c "import uvicorn; uvicorn.run('server:app', port=8001)"
  ```
- Then open: `http://localhost:8001`

---

## 📖 For More Details

See `README.md` for full documentation.

---

**Happy studying! 🚀**