# Update a feature

```
PUT /1/features/{id}
```

Update a feature

## Path Parameters

- `id` (integer) **(required)**

## Request Body

**Content-Type:** `application/json`

- `title` (string) **(required)**
  The new title of the feature

## Responses

### 200
Feature updated

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `title` (string)
- `test_count` (integer)
- `updated_at` (string)

### 400
Feature could not be updated

**Response fields:**
- `error` (string)

### 404
Feature not found

**Response fields:**
- `error` (string)