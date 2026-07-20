"""
Configuration file for Course AI Assistant
Copy this to 'config.py' and modify as needed

This file allows you to customize:
- API endpoints and timeouts
- Model parameters
- Chunk sizes and overlap
- Database paths
- UI behavior
"""

import os
from pathlib import Path

# ============================================================
# API CONFIGURATION
# ============================================================

# NVIDIA API Configuration
NVIDIA_API_KEY = os.environ.get("NVIDIA_API_KEY", "")
NVIDIA_API_URL = "https://integrate.api.nvidia.com/v1"

# Embedding Model
EMBEDDING_MODEL = "nvidia/nv-embedqa-e5-v5"

# Chat Model
CHAT_MODEL = "meta/llama-3.1-8b-instruct"

# API Timeouts (in seconds)
EMBEDDING_TIMEOUT = 30
CHAT_TIMEOUT = 60

# ============================================================
# RAG CONFIGURATION
# ============================================================

# Text Chunking
CHUNK_SIZE = 1000  # Characters per chunk
CHUNK_OVERLAP = 200  # Overlap between chunks

# Retrieval
TOP_K = 4  # Number of chunks to retrieve per query
MIN_SIMILARITY_SCORE = 0.3  # Minimum relevance score

# ============================================================
# LLM BEHAVIOR
# ============================================================

# Temperature: Controls randomness of responses
# 0.0 = Deterministic, 1.0 = Creative
DEFAULT_TEMPERATURE = 0.3

# Max Tokens: Maximum length of response
DEFAULT_MAX_TOKENS = 500

# System Prompt (customize if needed)
SYSTEM_PROMPT = (
    "You are SyllabusBot, a course assistant. Answer the student's question "
    "using ONLY the provided course material below. If the answer isn't in "
    "the material, say so clearly instead of guessing. Keep answers concise "
    "and student-friendly. Cite the source filename at the end of your answer."
)

# ============================================================
# DATABASE CONFIGURATION
# ============================================================

# ChromaDB Path
CHROMA_DB_PATH = "./course_kb"

# Collection Name
COLLECTION_NAME = "course_materials"

# ============================================================
# FILE PROCESSING
# ============================================================

# Root folder for course materials
COURSE_MATERIALS_ROOT = Path.home() / "Desktop" / "CourseMaterials"

# Supported file types
SUPPORTED_FORMATS = {
    ".pdf": "PDF Documents",
    ".docx": "Word Documents",
    ".pptx": "PowerPoint Presentations",
    ".txt": "Text Files",
    ".jpg": "JPEG Images",
    ".jpeg": "JPEG Images",
    ".png": "PNG Images",
    ".bmp": "Bitmap Images",
    ".tiff": "TIFF Images",
    ".tif": "TIFF Images",
    ".webp": "WebP Images"
}

# ============================================================
# FRONTEND CONFIGURATION
# ============================================================

# Default Theme
DEFAULT_THEME = "dark"  # "dark" or "light"

# UI Animation Speed (ms)
ANIMATION_DURATION = {
    "fast": 150,
    "smooth": 300,
    "slow": 500,
}

# Auto-scroll delay when new message appears
AUTO_SCROLL_DELAY = 100  # milliseconds

# Chat history limit
MAX_CHAT_HISTORY = 50  # Keep last N chats

# ============================================================
# SERVER CONFIGURATION
# ============================================================

# FastAPI Host and Port
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 8000

# CORS Settings
CORS_ORIGINS = [
    "*",  # Allow all origins (change in production)
]

# Max concurrent requests
MAX_CONCURRENT_REQUESTS = 10

# ============================================================
# LOGGING CONFIGURATION
# ============================================================

# Log Level
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL

# Log File (optional)
LOG_FILE = None  # Set to "logs/app.log" to enable file logging

# ============================================================
# ADVANCED CONFIGURATION
# ============================================================

# Embedding Cache Size
EMBEDDING_CACHE_SIZE = 1000

# Use GPU for embeddings (if available)
USE_GPU = False

# Batch processing for embeddings
BATCH_SIZE = 10

# Custom error messages
ERROR_MESSAGES = {
    "no_connection": "Unable to connect to AI. Please check your connection.",
    "no_documents": "No relevant information found in course materials.",
    "api_error": "An error occurred while processing your request.",
    "timeout": "Request timed out. Please try again.",
}

# ============================================================
# FEATURE FLAGS
# ============================================================

# Enable/disable features
FEATURES = {
    "voice_input": False,  # Voice to text (UI only)
    "file_upload": False,  # File attachment (UI only)
    "export_chat": True,   # Export conversation as PDF
    "share_link": False,   # Share conversation link
    "feedback_collection": True,  # Collect like/dislike feedback
    "chat_export": True,   # Export chats as JSON
}

# ============================================================
# PERFORMANCE TUNING
# ============================================================

# Cache responses for identical queries
CACHE_RESPONSES = True
CACHE_TTL = 3600  # Time to live in seconds

# Compress large responses
COMPRESS_RESPONSES = True

# Database optimization
DB_OPTIMIZE_INTERVAL = 300  # Seconds between optimizations

# ============================================================
# SECURITY SETTINGS
# ============================================================

# Require HTTPS in production
REQUIRE_HTTPS = False

# Rate limiting
RATE_LIMIT_ENABLED = False
RATE_LIMIT_REQUESTS = 100  # Per minute
RATE_LIMIT_WINDOW = 60  # Seconds

# API Key validation
API_KEY_VALIDATION = True

# ============================================================
# INTEGRATION SETTINGS
# ============================================================

# Email notifications (if implemented)
EMAIL_NOTIFICATIONS = False

# Webhook URL for events (if implemented)
WEBHOOK_URL = None

# Analytics tracking
ANALYTICS_ENABLED = False

# ============================================================
# USAGE
# ============================================================

"""
To use this configuration:

1. Copy this file and save as 'config.py'
2. Modify settings as needed
3. In server.py and ask_bot.py, import and use:
   
   from config import CHAT_MODEL, TOP_K, DEFAULT_TEMPERATURE
   
4. Restart the application

For sensitive settings (API keys), always use environment variables
instead of hardcoding them in this file.
"""