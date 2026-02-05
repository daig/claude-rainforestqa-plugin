# List run groups

```
GET /1/run_groups
```

List run groups

## Query Parameters

- `title` (string)
  Filter by title (case-insensitive)
- `sort[][title]` (array)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
Run groups retrieved

Returns an array of items.