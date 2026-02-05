# Create a new file for a test

```
POST /1/tests/{test_id}/files
```

Create a new file for a test

## Path Parameters

- `test_id` (integer) **(required)**
  A test ID

## Request Body

**Content-Type:** `application/json`

- `size` (string) **(required)**
  Size of the file
- `mime_type` (string) **(required)**
  Mime Type of the file
- `digest` (string)
  MD5 digest of file
- `name` (string)
  Name of the file

## Responses

### 201
Create a new file for a test