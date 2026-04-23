## Application overview

This is a simple FastAPI service that manages users in memory.

### Data model

User:
- id: int
- name: string
- email: string (must be unique, case-insensitive)

### Endpoints

GET /health
- returns {"status": "ok"}

GET /users
- returns paginated list of users

GET /users/{user_id}
- returns a single user
- 404 if not found

POST /users
- creates a new user
- email must be unique (case-insensitive)
- returns 201

DELETE /users/{user_id}
- deletes a user
- returns 204
- 404 if not found

### Storage

- In-memory list `_USERS`
- No persistence
- Tests reset state before each test

### Design rules

- IDs are generated as max(existing) + 1
- Email uniqueness is enforced manually
- No database yet (future extension)