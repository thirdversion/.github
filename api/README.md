# API Service

This directory contains a FastAPI application targeting Python 3.15.

## Getting Started

1. Create and activate a virtual environment using Python 3.15:
   ```bash
   python3.15 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies with `pip`:
   ```bash
   pip install -e .
   ```
3. Run the development server with auto-reload:
   ```bash
   uvicorn app.main:app --reload
   ```

Visit [http://localhost:8000](http://localhost:8000) to access the API. OpenAPI documentation is available at `/docs` and `/redoc`.
