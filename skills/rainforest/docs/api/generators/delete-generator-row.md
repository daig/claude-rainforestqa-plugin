# Delete a generator row

```
DELETE /1/generators/{generator_id}/rows/{row_id}
```

Delete a generator row

## Path Parameters

- `generator_id` (integer) **(required)**
  A generator ID
- `row_id` (integer) **(required)**
  A row ID

## Responses

### 200
Generator Row deleted

**Response fields:**
- `ok` (boolean)

### 400
Could not delete Generator Row

**Response fields:**
- `error` (string)

### 404
Generator or Generator Row not found

**Response fields:**
- `error` (string)