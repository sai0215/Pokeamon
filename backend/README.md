## Backend FastAPI Service

### Setup

1. **Activate the virtual environment** (from the `backend` directory):

```bash
source venv/bin/activate
```

2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

### Run the API

From the `backend` directory (with venv activated):

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

### Health Check

- **Endpoint**: `GET /health`  
- **Response**:

```json
{"status": "ok"}
```


