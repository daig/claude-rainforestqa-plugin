# Update an environment

```
PUT /1/environments/{environment_id}
```

Update an environment

## Path Parameters

- `environment_id` (string) **(required)**
  An environment ID

## Request Body

**Content-Type:** `application/json`

- `name` (string)
  The name of the environment
- `default` (boolean)
  Set this environment as the default
- `webhook` (string)
  Default webhook for new runs
- `webhook_enabled` (boolean)
  Use the webhook for new runs?

## Responses

### 200
Environment updated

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
Environment could not be updated

**Response fields:**
- `error` (string)

### 404
Environment not found

**Response fields:**
- `error` (string)