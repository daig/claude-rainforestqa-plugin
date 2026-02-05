# Invite a user to authenticated account

```
POST /1/users
```

Invite a user to authenticated account

## Request Body

**Content-Type:** `application/json`

- `email` (string) **(required)**
  The user's email
- `name` (string)
  The name of the user
- `password` (string)
  The password for this user

## Responses

### 201
Invite a user to authenticated account

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `client_analytics_id` (integer)
- `name` (string)
- `email` (string)
- `api_token` (string)
- `client_permissions` (string)
- `state` (string)
- `role` (string)
- `settings` (string)
- ... and 4 more fields