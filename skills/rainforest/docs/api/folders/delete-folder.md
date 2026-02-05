# Delete a folder

```
DELETE /1/folders/{id}
```

Delete a folder

## Path Parameters

- `id` (integer) **(required)**

## Responses

### 200
Folder deleted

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

### 404
Folder not found

**Response fields:**
- `error` (string)