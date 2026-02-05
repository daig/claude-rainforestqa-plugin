# List Commands

Read-only commands for querying Rainforest account resources. These commands return IDs needed for test filtering, run configuration, and other CLI operations.

## Available Commands

| Command | Lists | Returns |
|---------|-------|---------|
| `rainforest sites` | Web applications and projects | Site ID, Name, Category |
| `rainforest environments` | Deployment stages (Dev, QA, Staging, Production) | Environment ID, Name |
| `rainforest folders` | Smart folders (saved filters) | Folder ID, Name |
| `rainforest filters` | Same as `folders` (alias) | Folder ID, Name |
| `rainforest platforms` | Available browsers and devices | Platform ID, Description |
| `rainforest features` | Feature groupings for tests | Feature ID, Title |
| `rainforest run-groups` | Preconfigured run configurations | Run Group ID, Title |

## Purpose

Query account resources to obtain IDs for use with other commands:

| ID Type | Used With |
|---------|-----------|
| Site ID | `--site-id` in `run`, `download`; `--site-id` in `mobile-upload` |
| Environment ID | `--environment-id` in `run`, `mobile-upload` |
| Folder ID | `--folder-id` or `--filter-id` in `run`, `download` |
| Platform ID | `--platform` in `run`; `# platforms:` in RFML files |
| Feature ID | `--feature-id` in `run`, `download`; `# feature_id:` in RFML files |
| Run Group ID | `--run-group-id` in `run`, `download` |

## Output Format

All commands output ASCII tables with headers. Output is paginated internally (the CLI fetches all pages automatically).

```
+------------+----------------+----------+
| Site ID    | Site Name      | Category |
+------------+----------------+----------+
| 12345      | Main App       | Site     |
| 12346      | Mobile App iOS | iOS      |
+------------+----------------+----------+
```

## Authentication

All list commands require a valid API token. Set via:
- Environment variable: `RAINFOREST_API_TOKEN`
- Flag: `--token <token>`

Commands fail with an authentication error if no token is provided.

## Common Workflow

1. Run list command to find the needed ID
2. Note the ID from the output table
3. Use the ID in subsequent commands

## Sites vs Environments

**Sites** are distinct web properties: different applications, domains, or subdomains (e.g., `www.example.com`, `blog.example.com`, `mobile.example.com`). Each site has URLs configured for each environment.

**Environments** are deployment stages shared across all sites: Dev, QA, Staging, Production. When you create an environment, it becomes available to every site in your account.

The relationship: A site represents *what* you are testing (your application), while an environment represents *where* you are testing it (which deployment stage). A single site can have different URLs for different environments.

**Site Categories**:
| Category | Description |
|----------|-------------|
| `Site` | Standard web application |
| `iOS` | iOS mobile application |
| `Android` | Android mobile application |
| `Device Farm` | Device farm configuration |

## Folders vs Filters

The `filters` command is an alias for `folders`. Both return the same data: saved filters (historically called "smart folders").

Saved filters are dynamic test groupings based on conditions like tags. Unlike static folders, tests are automatically included or excluded based on filter criteria. When referenced in the CLI, use `--folder-id` or `--filter-id` interchangeably.

## Platforms

Platform IDs are string identifiers representing browser/OS combinations. The `platforms` command returns available platforms for your account.

**Desktop Browsers**:
- Chrome, Firefox, Edge, Safari on various Windows and macOS versions
- Legacy IE 10/11 on Windows 7

**Mobile Simulators**:
- Android phone/tablet emulators (Android 11-13)
- iOS iPhone/iPad simulators (iOS 14-17)

Platform IDs are used with `--platform` to specify which browsers/devices to run tests on. Multiple platforms can be specified by repeating the flag.

In RFML files, set default platforms with the `# platforms:` header (comma-separated list of platform IDs).
