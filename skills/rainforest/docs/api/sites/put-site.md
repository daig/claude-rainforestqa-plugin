# Update a site

```
PUT /1/sites/{site_id}
```

Update a site

## Path Parameters

- `site_id` (integer) **(required)**
  A site ID

## Request Body

**Content-Type:** `application/json`

- `name` (string)
  New name of site
- `default` (enum: True)
  Set this site as default
- `category` (enum: 'site', 'ios', 'android')
  Set the type of url
- `ai_generation_rules` (string)
  Set the AI generation rules for the site

## Responses

### 200
Site updated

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
Site could not be updated

**Response fields:**
- `error` (string)

### 404
Site not found

**Response fields:**
- `error` (string)