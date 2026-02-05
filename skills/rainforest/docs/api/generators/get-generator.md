# Get a generator

```
GET /1/generators/{generator_id}
```

Get a generator

## Path Parameters

- `generator_id` (integer) **(required)**
  A generator ID

## Query Parameters

- `slim` (boolean)
  If true, returns less data in order to reduce latency and response size

## Responses

### 200
Generator retrieved

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `name` (string)
- `description` (string)
- `generator_type` (string)
- `single_use` (boolean)
- `reusable` (boolean)
- `columns` (object)
- `data` (array)
- `row_count` (integer)
- ... and 4 more fields

### 404
Generator not found

**Response fields:**
- `error` (string)