# Select different client

```
POST /1/clients/select
```

Select different client

## Request Body

**Content-Type:** `application/json`

- `client_id` (integer) **(required)**
  Id of client that you want to switch to

## Responses

### 201
Switched to a different client

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `client_id` (integer)
- `name` (string)
- `enabled_features` (array)
- `enabled_atc_features` (array)
- `default_environment_id` (integer)
- `default_site_id` (integer)
- `api_token` (string)
- `algolia_key` (string)
- ... and 15 more fields

### 400
Cannot switch to the current client

**Response fields:**
- `error` (string)

### 401
Cannot switch to a client you do not have access to

**Response fields:**
- `error` (string)