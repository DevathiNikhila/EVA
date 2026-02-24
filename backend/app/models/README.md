# Models / DTOs

**DTOs (Data Transfer Objects)** = shapes of data crossing the API boundary (request body in, response body out). They are Pydantic models only; no business logic.

| Folder      | Role              | Examples                    |
|------------|-------------------|-----------------------------|
| `requests/`| **Input DTOs**    | Request body, query params  |
| `response/`| **Output DTOs**   | JSON response bodies        |

- One module per resource/feature (e.g. `chat_request.py`, `chat_response.py`).
- Routers use these for `Body`, `response_model`, validation and OpenAPI.
- Keep DTOs thin: validation + serialization only; no DB or service logic.
