# Runs

API endpoints for managing runs.

## Endpoints

- **GET** `/1/runs` - List runs
- **POST** `/1/runs` - Create a new run
- **GET** `/1/runs/historical_usage` - Get historical credit usage for runs
- **DELETE** `/1/runs/{run_id}` - Cancel a run
- **GET** `/1/runs/{run_id}` - Get a run
- **PUT** `/1/runs/{run_id}` - Update a run
- **GET** `/1/runs/{run_id}/junit` - Get a run's JUnit XML
- **POST** `/1/runs/{run_id}/rerun_all` - Create a rerun
- **POST** `/1/runs/{run_id}/rerun_failed` - Create a rerun
- **GET** `/1/runs/{run_id}/steps/{step_id}` - Get a step from a run
- **GET** `/1/runs/{run_id}/tests` - List tests for a run
- **POST** `/1/runs/{run_id}/tests/mark_as_viewed` - Mark tests as viewed
- **GET** `/1/runs/{run_id}/tests/{test_id}` - Get a test from a run
- **GET** `/1/runs/{run_id}/tests/{test_id}/comments` - List comments for a run test
- **GET** `/1/runs/{run_id}/usages` - List usages for a run
