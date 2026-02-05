# Create a new feature

```
POST /1/features
```

Create a new feature

## Request Body

**Content-Type:** `application/json`

- `title` (string) **(required)**
  The title of the feature

## Responses

### 201
Feature created

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `title` (string)
- `test_count` (integer)
- `updated_at` (string)

### 400
Feature could not be created

**Response fields:**
- `error` (string)