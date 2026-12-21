| Method | Endpoint | Status codes |
|---|---|---|
| GET | /health | 200 |
| POST | /ask | 200, 422, 502 |
| POST | /requests | 201, 422 |
| POST | /requests/{id}/confirm | 200, 404, 409 |
| POST | /documents | 201, 413, 415, 422 |

500 ممكن يرجع من أي endpoint. شكل الـ error: `{"error": {"code": "...", "message": "..."}}`
