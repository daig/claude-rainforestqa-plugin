# Update a user

```
PUT /1/users/{user_id}
```

Update a user

## Path Parameters

- `user_id` (integer) **(required)**
  A user ID

## Request Body

**Content-Type:** `application/json`

- `name` (string)
  The name of the user
- `email` (string)
  The email address for this user
- `password` (string)
  A new password for this user
- `current_password` (string)
  This user's current password
- `invite_token` (string)
  The invite token sent to the user on first invite. Must be present when setting the password for the first time.
- `role` (enum: 'owner', 'member')
  Primary account can pass ownership by setting this to 'owner'

## Responses

### 200
Update a user

**Response fields:**
- `id` (integer)
- `created_at` (string)
- `client_analytics_id` (integer)
- `name` (string)
- `email` (string)
- `api_token` (string)
- `client_permissions` (string)
- `state` (string)
- `role` (string)
- `settings` (string)
- ... and 4 more fields