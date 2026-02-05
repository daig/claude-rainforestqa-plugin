# List sites

```
GET /1/sites
```

List sites

## Query Parameters

- `name` (string)
  Filter by name (case-insensitive)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
Retrieved sites

Returns an array of items.