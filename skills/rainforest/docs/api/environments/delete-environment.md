# Delete an environment

```
DELETE /1/environments/{environment_id}
```

Delete an environment and its associated site-environments

## Path Parameters

- `environment_id` (string) **(required)**
  An environment ID

## Responses

### 200
Environment deleted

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

### 400
Environment could not be deleted

**Response fields:**
- `error` (string)

### 404
Environment not found

**Response fields:**
- `error` (string)