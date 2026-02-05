# Get a user's account information

```
GET /1/users/{user_id}
```

Get a user's account information

## Path Parameters

- `user_id` (integer) **(required)**
  A user ID

## Responses

### 200
Get a user's account information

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