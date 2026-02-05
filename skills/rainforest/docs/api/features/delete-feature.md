# Delete a feature

```
DELETE /1/features/{id}
```

Delete a feature

## Path Parameters

- `id` (integer) **(required)**

## Responses

### 200
Feature deleted

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `title` (string)
- `test_count` (integer)
- `updated_at` (string)

### 404
Feature not found

**Response fields:**
- `error` (string)