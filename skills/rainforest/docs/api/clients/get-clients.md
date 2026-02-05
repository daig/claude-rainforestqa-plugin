# Fetch your account details

```
GET /1/clients
```

Fetch your account details

## Responses

### 200
Retrieved account details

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