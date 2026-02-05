# Get a generator row

```
GET /1/generators/{generator_id}/rows/{row_id}
```

Get a generator row

## Path Parameters

- `generator_id` (integer) **(required)**
  A generator ID
- `row_id` (integer) **(required)**
  A row ID

## Responses

### 200
Generator Row retrieved

**Response fields:**
- `id` (integer)
- `data` (object)

### 404
Generator or Generator Row not found

**Response fields:**
- `error` (string)