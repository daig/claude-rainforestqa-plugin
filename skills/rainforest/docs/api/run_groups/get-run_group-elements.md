# Get run group elements

```
GET /1/run_groups/{id}/elements
```

Get run group elements

## Path Parameters

- `id` (integer) **(required)**

## Query Parameters

- `sort[][title]` (array)
- `sort[][created_at]` (array)
- `sort[][updated_at]` (array)
- `sort[][priority]` (array)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
Run group elements retrieved

Returns an array of items.

### 404
Run group not found

**Response fields:**
- `error` (string)