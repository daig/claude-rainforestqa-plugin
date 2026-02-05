# List tags

```
GET /1/tags
```

List tags

## Query Parameters

- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100
- `name` (string)
  Filter by name (case-insensitive)

## Responses

### 200
Tags retrieved

Returns an array of items.