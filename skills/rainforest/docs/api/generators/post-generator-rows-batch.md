# Create multiple generator rows

```
POST /1/generators/{generator_id}/rows/batch
```

Create multiple generator rows

## Path Parameters

- `generator_id` (integer) **(required)**
  A generator ID

## Request Body

**Content-Type:** `application/json`

- `data` (array) **(required)**
  An array of Generator Row data objects. Keys are column IDs.

## Responses

### 201
Generator Rows created

Returns an array of items.

### 400
Generator Rows could not be created

**Response fields:**
- `error` (string)

### 404
Generator not found

**Response fields:**
- `error` (string)