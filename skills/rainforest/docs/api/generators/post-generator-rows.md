# Create a new generator row

```
POST /1/generators/{generator_id}/rows
```

Create a new generator row

## Path Parameters

- `generator_id` (integer) **(required)**
  A generator ID

## Request Body

**Content-Type:** `application/json`

- `data` (object) **(required)**
  A Generator Row data object. Keys are column IDs.

## Responses

### 201
Generator Row created

**Response fields:**
- `id` (integer)
- `data` (object)

### 400
Generator Row could not be created

**Response fields:**
- `error` (string)

### 404
Generator not found

**Response fields:**
- `error` (string)