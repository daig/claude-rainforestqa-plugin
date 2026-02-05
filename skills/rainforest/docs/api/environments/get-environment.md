# Get an environment

```
GET /1/environments/{environment_id}
```

Get an environment

## Path Parameters

- `environment_id` (string) **(required)**
  An environment ID

## Responses

### 200
Environment retrieved

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `name` (boolean)
- `default` (boolean)
- `webhook` (string)
- `webhook_enabled` (boolean)
- `is_temporary` (boolean)
- `deleted_at` (string)
- `site_environments` (array)
- `will_delete_after` (string)

### 404
Environment not found

**Response fields:**
- `error` (string)