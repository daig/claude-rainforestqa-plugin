# List users

```
GET /1/users
```

List users

## Query Parameters

- `name` (string)
  Filter by name (case-insensitive)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
List users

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