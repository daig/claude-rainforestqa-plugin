# Get runs for a run group

```
GET /1/run_groups/{id}/runs
```

Get runs for a run group

## Path Parameters

- `id` (integer) **(required)**

## Query Parameters

- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
Run group runs retrieved

Returns an array of items.

### 404
Run group not found

**Response fields:**
- `error` (string)