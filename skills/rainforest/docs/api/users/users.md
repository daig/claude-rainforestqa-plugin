# Users

API endpoints for managing users.

## Endpoints

- **GET** `/1/users` - List users
- **POST** `/1/users` - Invite a user to authenticated account
- **GET** `/1/users/all` - List all users with and without permissions
- **PUT** `/1/users/permissions` - Update user permissisons
- **POST** `/1/users/reset_password` - Reset the password for an email
- **DELETE** `/1/users/{user_id}` - Delete a user account
- **GET** `/1/users/{user_id}` - Get a user's account information
- **PUT** `/1/users/{user_id}` - Update a user
- **DELETE** `/1/users/{user_id}/omniauth/{provider}` - Delete a user's Omniauth provider profile
- **PUT** `/1/users/{user_id}/regenerate_api_token` - Rotate a user's API token
