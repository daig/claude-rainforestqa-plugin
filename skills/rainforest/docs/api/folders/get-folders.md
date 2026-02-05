# List folders

```
GET /1/folders
```

List folders

## Query Parameters

- `page` (integer)
  Page of results to display
- `page_size` (integer)
  Number of results to return per page; maximum: 100
- `title` (string)
  Filter by title (case-insensitive)
- `type` (string)
  Filter by type

## Responses

### 200
Folders retrieved

Returns an array of items.