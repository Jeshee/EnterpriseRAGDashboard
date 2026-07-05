"""
Enterprise RAG Dashboard Configuration Module

This module contains all configuration settings for the Enterprise RAG Dashboard application.
Settings are defined as Python constants (uppercase names) for easy access throughout the app.
"""

import os
from pathlib import Path

# ============================================================================
# APPLICATION INFORMATION
# ============================================================================
# Basic application metadata
APP_TITLE = "Enterprise RAG Dashboard"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Enterprise-grade Retrieval-Augmented Generation Dashboard"

# ============================================================================
# FILE AND DIRECTORY PATHS
# ============================================================================
# Base directory for the application
BASE_DIR = Path(__file__).parent.resolve()

# Path to Excel data folder where source documents are stored
EXCEL_DATA_FOLDER = BASE_DIR / "data"

# Path to Chroma database for vector storage and retrieval
CHROMA_DB_PATH = BASE_DIR / "chroma_db"

# ============================================================================
# OLLAMA MODEL CONFIGURATION
# ============================================================================
# Main LLM model name for text generation and RAG processing
OLLAMA_MODEL_NAME = "qwen3:8b"

# Embedding model used for vectorizing documents and queries
EMBEDDING_MODEL = "nomic-embed-text"

# Ollama API base URL (modify if running on different host/port)
OLLAMA_BASE_URL = "http://localhost:11434"

# ============================================================================
# FILE UPLOAD AND PROCESSING SETTINGS
# ============================================================================
# Supported Excel file extensions for data ingestion
SUPPORTED_EXCEL_EXTENSIONS = [".xlsx", ".xls", ".csv"]

# Maximum file upload size in MB
MAX_UPLOAD_FILE_SIZE_MB = 50

# Maximum file upload size in bytes
MAX_UPLOAD_FILE_SIZE_BYTES = MAX_UPLOAD_FILE_SIZE_MB * 1024 * 1024

# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================
# Logging level: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOGGING_LEVEL = "INFO"

# Log file path
LOG_FILE_PATH = BASE_DIR / "logs" / "app.log"

# ============================================================================
# RAG AND RETRIEVAL SETTINGS
# ============================================================================
# Number of documents to retrieve for context
RETRIEVAL_TOP_K = 5

# Similarity score threshold for document relevance (0.0 to 1.0)
SIMILARITY_THRESHOLD = 0.3

# ============================================================================
# VALIDATION AND SAFETY SETTINGS
# ============================================================================
# Ensure required directories exist
EXCEL_DATA_FOLDER.mkdir(parents=True, exist_ok=True)
CHROMA_DB_PATH.mkdir(parents=True, exist_ok=True)
LOG_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
