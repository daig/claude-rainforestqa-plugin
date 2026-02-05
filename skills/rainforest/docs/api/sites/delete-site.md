# Delete a site

```
DELETE /1/sites/{site_id}
```

Delete a site and its associated site-environments

## Path Parameters

- `site_id` (integer) **(required)**
  A site ID

## Responses

### 200
Site deleted

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `name` (string)
- `default` (boolean)
- `category` (string)
- `ai_generation_rules` (string)
- `snippet_count` (integer)
- `test_count` (integer)

### 400
Site could not be deleted

**Response fields:**
- `error` (string)

### 404
Site not found

**Response fields:**
- `error` (string)