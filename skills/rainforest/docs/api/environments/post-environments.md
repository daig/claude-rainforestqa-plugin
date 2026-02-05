# Create a new environment

```
POST /1/environments
```

Create a new environment and corresponding site-environments for each site as well

## Request Body

**Content-Type:** `application/json`

- `name` (string) **(required)**
  The name of the environment
- `webhook` (string)
  Default webhook to call before starting new runs
- `webhook_enabled` (boolean)
  Use the webhook for new runs?
- `default` (boolean)
  Set this environment as the default
- `url` (string)
  Default base URL for tests run in this environment
- `is_temporary` (boolean)
  Should this be deleted after 72 hours of use?

## Responses

### 201
Environment created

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
Environment could not be created

**Response fields:**
- `error` (string)