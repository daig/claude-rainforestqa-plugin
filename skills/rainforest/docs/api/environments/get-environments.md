# List environments

```
GET /1/environments
```

List environments

## Query Parameters

- `name` (string)
  Filter by name (case-insensitive)
- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100

## Responses

### 200
Retrieved environments

Returns an array of items.