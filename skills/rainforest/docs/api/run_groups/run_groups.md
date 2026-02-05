# Run Groups

API endpoints for managing run groups.

## Endpoints

- **GET** `/1/run_groups` - List run groups
- **POST** `/1/run_groups` - Create a new run group
- **DELETE** `/1/run_groups/{id}` - Delete a run group
- **GET** `/1/run_groups/{id}` - Get a run group
- **PUT** `/1/run_groups/{id}` - Update a run group
- **GET** `/1/run_groups/{id}/elements` - Get run group elements
- **POST** `/1/run_groups/{id}/elements` - Add an element to a run group
- **DELETE** `/1/run_groups/{id}/elements/batch` - Remove multiple elements from a run group
- **POST** `/1/run_groups/{id}/elements/batch` - Add multiple elements to a run group
- **DELETE** `/1/run_groups/{id}/elements/{element_id}` - Remove an element from a run group
- **GET** `/1/run_groups/{id}/elements/{element_id}` - Get an element from a run group
- **GET** `/1/run_groups/{id}/runs` - Get runs for a run group
- **POST** `/1/run_groups/{id}/runs` - Create a new run group run
