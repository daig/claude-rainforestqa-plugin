# Tests

API endpoints for managing tests.

## Endpoints

- **DELETE** `/1/tests` - Delete multiple tests
- **GET** `/1/tests` - List tests
- **POST** `/1/tests` - Create a new test
- **PUT** `/1/tests` - Update multiple tests
- **GET** `/1/tests/credit_cost` - List credit costs for a selection of tests
- **POST** `/1/tests/duplicate` - Duplicate multiple tests
- **DELETE** `/1/tests/tags` - Remove tags from a group of tests
- **POST** `/1/tests/tags` - Tag a group of tests
- **DELETE** `/1/tests/{test_id}` - Delete a test
- **GET** `/1/tests/{test_id}` - Get a test
- **PUT** `/1/tests/{test_id}` - Update a test
- **GET** `/1/tests/{test_id}/automation_history` - Run and generation history for a test
- **GET** `/1/tests/{test_id}/comments` - Comment history for a test
- **GET** `/1/tests/{test_id}/files` - Get files for a test
- **POST** `/1/tests/{test_id}/files` - Create a new file for a test
- **GET** `/1/tests/{test_id}/history` - Run history for a test
- **PUT** `/1/tests/{test_id}/regenerate` - Regenerate a test with AI from a new prompt
- **GET** `/1/tests/{test_id}/run_group_elements` - Get list of run group elements directly or indirectly linked to the test
- **GET** `/1/tests/{test_id}/test_versions/{test_version_id}` - Get a test version
