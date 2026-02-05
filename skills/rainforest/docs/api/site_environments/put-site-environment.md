# Update a site-environment

```
PUT /1/site_environments/{site_environment_id}
```

Update a site-environment

## Path Parameters

- `site_environment_id` (integer) **(required)**
  A site environment ID

## Request Body

**Content-Type:** `application/json`

- `url` (string)
  New URL of the site in this environment

## Responses

### 200
Site-environment updated

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `title` (string)
- `type` (string)
- `logic` (array)
- `filters` (array)
- `test_count` (integer)
- `tests` (array)
- `updated_at` (string)

### 400
Could not update site-environment

**Response fields:**
- `error` (string)

### 404
Site-environment not found

**Response fields:**
- `error` (string)