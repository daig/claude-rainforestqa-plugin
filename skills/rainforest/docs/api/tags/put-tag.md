# Rename a tag

```
PUT /1/tags/{name}
```

Rename a tag

## Path Parameters

- `name` (string) **(required)**
  Tag name

## Request Body

**Content-Type:** `application/json`

- `new_name` (string) **(required)**
  The new tag name

## Responses

### 200
Tag renamed

**Response fields:**
- `name` (string)
- `test_count` (integer)
- `snippet_count` (integer)