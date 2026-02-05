# List generator rows

```
GET /1/generators/{generator_id}/rows
```

List generator rows

## Path Parameters

- `generator_id` (integer) **(required)**
  A generator ID

## Query Parameters

- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Header Parameters

- `Accept` (string)
  What format data to receive

## Responses

### 200
Retrieved generator rows (JSON format)

Returns an array of items.

Returns an array of items.

### 202
CSV currently being generated, please try again.

### 302
Redirecting to CSV file

### 400
CSV could not be generated

**Response fields:**
- `error` (string)

**Response fields:**
- `error` (string)

### 404
Generator not found

**Response fields:**
- `error` (string)

**Response fields:**
- `error` (string)