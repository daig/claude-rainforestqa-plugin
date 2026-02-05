# Mobile-Upload Command Reference

The `mobile-upload` command uploads mobile application files to Rainforest for mobile app testing.

```
rainforest mobile-upload [options] <path to mobile app file>
```

## Purpose

Uploads a mobile app binary (IPA or APK) to Rainforest's cloud storage and associates it with a specific site-environment configuration. After upload, the app becomes available for mobile test execution on Rainforest's virtual device infrastructure.

## When to Use

- **Mobile app testing**: Upload new builds for testing on iOS or Android virtual devices
- **CI/CD pipelines**: Automate app uploads as part of mobile release workflows
- **Environment-specific builds**: Deploy different app versions to staging, QA, or production test environments
- **Multi-app sites**: Upload multiple apps to a single site using different app slots

## When NOT to Use

- **Web testing**: Web applications use URLs, not uploaded app files
- **Unsupported formats**: Files must be valid mobile app packages (see supported types below)
- **Desktop applications**: Only iOS and Android mobile apps are supported

## Supported File Types

| Extension | Platform | Description |
|-----------|----------|-------------|
| `.ipa` | iOS | iOS App Store Package |
| `.apk` | Android | Android Package |
| `.aab` | Android | Android App Bundle |
| `.zip` | Both | Compressed app archive |
| `.gz` | Both | Gzip compressed archive |
| `.tar.gz` | Both | Tarball archive |

The file extension must match one of these formats exactly (case-insensitive).

## Required Parameters

| Parameter | Description |
|-----------|-------------|
| `--site-id <ID>` | The numeric site ID for the mobile app. Required. |
| `--environment-id <ID>` | The numeric environment ID where the app will be available. Required. |

Both parameters must be valid integers corresponding to existing site and environment configurations in your Rainforest account.

## Optional Parameters

| Parameter | Description |
|-----------|-------------|
| `--app-slot <N>` | Slot number (1-100) for sites with multiple apps. Default: 1. |

## Finding Site and Environment IDs

Use the list commands to discover available IDs:

```
rainforest sites
```
Returns all sites with their IDs. Mobile apps are configured as sites in Rainforest.

```
rainforest environments
```
Returns all environments with their IDs. Each environment represents a distinct testing configuration.

## App Slots

Sites can host multiple mobile apps using the app slot mechanism:

- **Single-app sites**: Use the default slot 1 (omit `--app-slot`)
- **Multi-app sites**: Specify slots 1-100 to upload different apps to the same site-environment

Each slot maintains its own app binary. When tests reference a multi-app site, they can specify which app slot to use.

Slot assignment:
- Slot numbers are 1-indexed (1 to 100)
- Uploading to an existing slot replaces the previous app
- Slots can be non-contiguous (e.g., use slots 1, 5, and 10)

## Upload Process

1. CLI validates file extension against allowed types
2. CLI requests a presigned upload URL from Rainforest API
3. File uploads directly to cloud storage (S3)
4. Rainforest updates the site-environment URL to reference the uploaded app

The upload uses streaming to handle large app files efficiently.

## CI/CD Integration

Mobile release pipelines typically:
1. Build the app (IPA/APK)
2. Upload to Rainforest using `mobile-upload`
3. Trigger test runs using `run` command
4. Gate releases on test results

Pipeline requirements:
- `RAINFOREST_API_TOKEN` environment variable or `--token` flag
- Access to the built app artifact
- Known site-id and environment-id values

The command exits with code 0 on success, non-zero on failure. Check exit codes to determine pipeline continuation.

## Error Conditions

| Error | Cause |
|-------|-------|
| "Mobile app file path not specified" | No file path argument provided |
| "Invalid file extension" | File extension not in allowed list |
| "site-id flag required" | Missing `--site-id` parameter |
| "environment-id flag required" | Missing `--environment-id` parameter |
| "site-id must be an integer" | Invalid site-id format |
| "environment-id must be an integer" | Invalid environment-id format |
| "app-slot must be an integer (1 to 100)" | Invalid app-slot value |
| "SiteEnvironment not found" | The site-id and environment-id combination does not exist |

## API Operations

The command performs three API operations:
1. `GET /uploads` - Obtains presigned POST data for S3 upload
2. `POST` to S3 - Uploads the app file directly to cloud storage
3. `PUT /site_environments/{id}` - Updates the site-environment URL to reference the uploaded app
