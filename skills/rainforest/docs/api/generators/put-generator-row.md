# Update a generator row

```
PUT /1/generators/{generator_id}/rows/{row_id}
```

Update a generator row

## Path Parameters

- `generator_id` (integer) **(required)**
  A generator ID
- `row_id` (integer) **(required)**
  A row ID

## Request Body

**Content-Type:** `application/json`

- `data` (object) **(required)**
  A Generator Row data object. Keys are column IDs.

## Responses

### 200
Generator Row updated

**Response fields:**
- `id` (integer)
- `data` (object)

### 400
Could not update Generator Row

**Response fields:**
- `error` (string)

### 404
Generator or Generator Row not found

**Response fields:**
- `error` (string)