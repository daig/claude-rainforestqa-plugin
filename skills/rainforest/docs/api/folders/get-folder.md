# Get a folder

```
GET /1/folders/{id}
```

Get folder details including a paginated list of tests

## Path Parameters

- `id` (integer) **(required)**

## Query Parameters

- `without_tests` (boolean)
  Return folder data without tests and test_count
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
Folder retrieved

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