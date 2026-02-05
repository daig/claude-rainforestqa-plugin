# Get a site

```
GET /1/sites/{site_id}
```

Get a site

## Path Parameters

- `site_id` (integer) **(required)**
  A site ID

## Responses

### 200
Site retrieved

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `name` (string)
- `default` (boolean)
- `category` (string)
- `ai_generation_rules` (string)
- `snippet_count` (integer)
- `test_count` (integer)

### 404
Site not found

**Response fields:**
- `error` (string)