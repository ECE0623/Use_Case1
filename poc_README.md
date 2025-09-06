# Mock ServiceNow MCP Server (POC)

This folder contains a minimal Python-based mock of a ServiceNow MCP server for incident creation via REST API.

## Files

- `server.py`: Flask server providing endpoints to create and list incidents.
- `test_client.py`: Example Python client to test the REST API.
- `README.md`: This file.

## Usage

### 1. Start the Mock Server

```bash
cd poc
pip install flask
python server.py
```

The server will run at `http://127.0.0.1:5000`.

### 2. Test with the Example Client

In a new terminal:

```bash
pip install requests
python test_client.py
```

This will create a test incident and list all incidents.

## REST API Endpoints

- `POST /api/incident`
  - Body JSON: `{ "short_description": "...", "details": "..." }`
  - Response: Created incident object.
- `GET /api/incident`
  - Lists all created incidents (in-memory for POC).

---

**Note:** This is a mock server for POC/testing only. No data is persisted.