# Delete a tag

```
DELETE /1/tags/{name}
```

Remove a tag from all tests

## Path Parameters

- `name` (string) **(required)**
  Tag name

## Responses

### 200
Tag deleted

**Response fields:**
- `name` (string)
- `test_count` (integer)
- `snippet_count` (integer)