# TASK_4 — API Caller

This script sends a prompt to a chat-completion-compatible API.

Setup

- Export an API key via an environment variable. Supported variables:
  - `OPENAI_API_KEY` (preferred)
  - `GROQ_API_KEY` (fallback)
- Optionally set `API_URL` to override the default endpoint.

Example (PowerShell):

```powershell
$env:OPENAI_API_KEY = "sk-..."
python api_caller.py
```

Behavior

- If no API key is found the script exits with a helpful error and writes `response_log.json` with the error.
- Detailed API response logs are written to `response_log.json` and output saved to `ai_output.txt`.
