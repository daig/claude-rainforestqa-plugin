# Update user permissisons

```
PUT /1/users/permissions
```

Update user permissisons

## Request Body

**Content-Type:** `application/json`

- `users` (array) **(required)**
  Array items:
    - `email` (string) **(required)**
      The Email of the user
    - `permissions` (array) **(required)**
      Array of client ids that this will have access to

## Responses

### 200
Update user permissisons