# RFML Syntax Reference

Rainforest Markup Language (RFML) is a plain-text format for defining Rainforest tests. RFML files (`.rfml`) enable version-controlled test definitions that can be managed alongside your codebase.

## File Structure

A complete RFML file has three sections:

```
#! <rfml_id>
# title: <title>
# start_uri: <path>
# type: <test|snippet>
# [optional metadata fields...]

<action line>
<question line>

<action line>
<question line>
```

## RFML ID (Required)

The RFML ID uniquely identifies the test across your Rainforest account.

**Syntax:** `#! <id>`

**Rules:**
- Must be the first non-empty line in the file
- Must be unique across all tests in your account
- Can be a UUID or a custom identifier (e.g., `login_test`, `checkout_flow_v2`)
- Custom IDs should use only letters, numbers, underscores, and hyphens

**Examples:**
```
#! a1b2c3d4-e5f6-7890-abcd-ef1234567890
#! login_test
#! checkout_flow_v2
```

## Metadata Fields

Metadata fields define test properties. They use the syntax `# field: value`.

### Required Fields

| Field | Syntax | Description |
|-------|--------|-------------|
| `title` | `# title: <value>` | Display name of the test |
| `start_uri` | `# start_uri: <path>` | Initial page path (e.g., `/login`, `/dashboard`) |
| `type` | `# type: <test\|snippet>` | `test` for runnable tests, `snippet` for reusable components |

### Optional Fields

| Field | Syntax | Type | Default | Description |
|-------|--------|------|---------|-------------|
| `site_id` | `# site_id: <id>` | integer | - | Associates test with a specific site |
| `platforms` | `# platforms: <id1>, <id2>` | csv | account default | Platform IDs to run on (comma-separated) |
| `tags` | `# tags: <tag1>, <tag2>` | csv | - | Test tags for filtering (comma-separated) |
| `feature_id` | `# feature_id: <id>` | integer | - | Associates test with a feature |
| `state` | `# state: <enabled\|disabled\|draft>` | enum | enabled | Test availability state |
| `priority` | `# priority: <P1\|P2\|P3>` | enum | (none) | Test priority level |
| `execute` | `# execute: <true\|false>` | boolean | true | Whether test runs with `rainforest run -f` |

## Test Steps

Each step consists of two lines separated by a blank line from the next step.

### Step Structure

```
<action line - instruction for the tester>
<question line - must contain ? - yes/no verification>
```

### Rules

- **Action line**: Describes what the tester should do
- **Question line**: Must contain a `?` character; phrased as a yes/no question
- **Blank line**: Required between steps
- **Minimum**: At least one complete step (action + question) is required

### Example

```
Navigate to the login page and enter "testuser" in the username field.
Is the username field populated with "testuser"?

Click the Submit button.
Does the dashboard page load successfully?
```

## Embedded Tests (Snippets)

Embed another test's steps using its RFML ID.

**Syntax:** `- <rfml_id>`

### Redirect Behavior

By default, embedding a snippet navigates to that snippet's `start_uri`. Control this with the `redirect` directive:

```
# redirect: false
- login_snippet
```

| Directive | Behavior |
|-----------|----------|
| `# redirect: true` | Navigate to snippet's `start_uri` before executing (default) |
| `# redirect: false` | Execute snippet steps without navigation |

### Example

```
#! checkout_test
# title: Complete Checkout Flow
# start_uri: /products
# type: test

Add an item to the cart.
Is the item added to your cart?

# redirect: false
- payment_snippet

Confirm the order.
Is the order confirmation displayed?
```

## File References

Embed screenshots and downloadable files in test steps.

### Screenshots

**Syntax:** `{{ file.screenshot(<relative_path>) }}`

```
Compare the page to {{ file.screenshot(./expected_dashboard.png) }}.
Does the page match the screenshot?
```

### Downloadable Files

**Syntax:** `{{ file.download(<relative_path>) }}`

```
Download the file from {{ file.download(./test_data.csv) }}.
Was the file downloaded successfully?
```

### Path Resolution

- Paths are relative to the RFML file location
- After upload, file references are transformed to Rainforest-hosted URLs
- Supported image formats: `.png`, `.jpg`, `.jpeg`, `.gif`
- Any file type can be used for downloads

## Test Data Variables

Insert dynamic values into test steps using the `{{group.field}}` syntax.

### Built-In Variables

#### Random Data (`random.*`)

| Variable | Description | Example |
|----------|-------------|---------|
| `{{random.email}}` | Unique email address | `abc123@e.rainforestqa.com` |
| `{{random.inbox}}` | Email inbox URL (paired with `random.email`) | `rainforestqa.com/abc123` |
| `{{random.first_name}}` | Random first name | `Alice` |
| `{{random.last_name}}` | Random last name | `Smith` |
| `{{random.full_name}}` | Random full name | `Alice Smith` |
| `{{random.password}}` | Random password | `yGehSMZt` |
| `{{random.number}}` | Random number (1-1,000,000,000) | `848598698` |
| `{{random.phone_number}}` | US phone number | `415-555-1212` |
| `{{random.address_line1}}` | Street address | `123 Main St` |
| `{{random.address_line2}}` | Secondary address | `Apt. 992` |
| `{{random.address_city}}` | City name | `San Francisco` |
| `{{random.address_state}}` | US state name | `California` |
| `{{random.address_zip}}` | ZIP+4 code | `94104-0231` |
| `{{random.address_zip5}}` | 5-digit ZIP code | `94104` |
| `{{random.address_country}}` | Country name | `United States` |
| `{{random.ssn}}` | Fake SSN | `306-18-8104` |
| `{{random.company}}` | Company name | `Schoen, LLC` |
| `{{random.image}}` | URL to random image | AWS S3 hosted URL |

#### Date/Time Data (`date_time.*`)

| Variable | Description | Example |
|----------|-------------|---------|
| `{{date_time.now}}` | ISO 8601 timestamp | `2022-03-29T15:11:30+00:00` |
| `{{date_time.mm_dd_yyyy}}` | Date (MM/DD/YYYY) | `03/29/2022` |
| `{{date_time.yyyymmdd}}` | Date (YYYYMMDD) | `20220329` |
| `{{date_time.hhmm}}` | Time (HHMM, 24hr UTC) | `1511` |
| `{{date_time.hhmmss}}` | Time (HHMMSS, 24hr UTC) | `151130` |
| `{{date_time.week_ago_yyyymmdd}}` | One week ago | `20220322` |
| `{{date_time.tomorrow_yyyymmdd}}` | Tomorrow's date | `20220330` |
| `{{date_time.a_week_today_yyyymmdd}}` | One week from now | `20220405` |
| `{{date_time.a_month_today_yyyymmdd}}` | One month from now | `20220429` |

**Custom date formats:** Append format string, e.g., `{{date_time.now(%d/%m/%Y)}}` for `29/03/2022`. See [Ruby strftime](https://docs.ruby-lang.org/en/3.2/strftime_formatting_rdoc.html) for format codes.

#### Rainforest Data (`rainforest.*`)

| Variable | Description |
|----------|-------------|
| `{{rainforest.url_base}}` | Base URL of the test's start_uri |
| `{{rainforest.environment_id}}` | Current environment ID |
| `{{rainforest.test_id}}` | Current test ID |

#### SMS Data (`sms.*`)

| Variable | Description |
|----------|-------------|
| `{{sms.number}}` | Phone number from Rainforest SMS pool |
| `{{sms.inbox}}` | URL to view received SMS messages |

**Note:** Only one `{{sms.number}}` per test.

### User-Defined Variables

#### Static Data

Single values shared across tests. Syntax: `{{group_name.field_name}}`

Example: `{{credit_cards.test_visa}}`

#### Dynamic Data (Tabular)

Values from uploaded CSV files. Each row provides unique data per test execution.

Example: `{{logins.email}}`, `{{logins.password}}`

#### Conditional/Environmental Data

Environment-specific values using nested placeholders:

```
{{my_data.value_{{rainforest.environment_id}}}}
```

## Comments and Description

Lines starting with `#` that don't match a recognized metadata field become part of the test description.

```
#! my_test
# title: My Test
# start_uri: /
# type: test
# This is part of the description
# As is this line

First step action.
First step question?
```

Unrecognized `# field:` lines are silently ignored.

## Complete Examples

### Minimal Test

```
#! minimal_test
# title: Minimal Test Example
# start_uri: /
# type: test

Navigate to the homepage.
Is the homepage displayed?
```

### Full-Featured Test

```
#! full_featured_test
# title: Complete Login and Dashboard Test
# start_uri: /login
# type: test
# tags: smoke, login, critical
# site_id: 12345
# platforms: 1001, 1002, 1003
# feature_id: 789
# state: enabled
# priority: P1
# execute: true
# This test verifies the complete login flow
# and checks dashboard elements after authentication.

Enter {{logins.email}} in the email field.
Is the email field populated?

Enter {{logins.password}} in the password field and click Login.
Are you redirected to the dashboard?

Verify the welcome message shows {{random.first_name}}.
Does the welcome message display correctly?
```

### Snippet

```
#! login_snippet
# title: Standard Login Flow
# start_uri: /login
# type: snippet

Enter {{logins.email}} in the email field.
Is the email field populated?

Enter {{logins.password}} in the password field.
Is the password field populated?

Click the Login button.
Is the login successful?
```

### Test with Embedded Snippet

```
#! dashboard_test
# title: Dashboard After Login
# start_uri: /login
# type: test
# tags: dashboard

# redirect: true
- login_snippet

Navigate to the settings page.
Is the settings page displayed?

Update the profile name to {{random.full_name}}.
Is the profile name updated successfully?
```

## Validation Rules

Common validation errors:

| Error | Cause |
|-------|-------|
| Missing RFML ID | First line must be `#! <id>` |
| Duplicate RFML ID | ID already exists in account |
| Missing required field | `title`, `start_uri`, or `type` not specified |
| Invalid type | `type` must be `test` or `snippet` |
| No steps | At least one action/question pair required |
| Missing question mark | Question line must contain `?` |
| Invalid embedded test | Referenced RFML ID doesn't exist |
| Circular embedding | Snippet embeds itself (directly or indirectly) |

## Primary Sources

| Source | URL |
|--------|-----|
| Rainforest CLI GitHub | https://github.com/rainforestapp/rainforest-cli |
| Rainforest Help Center | https://help.rainforestqa.com |
| API Reference | https://help.rainforestqa.com/reference |
| Test Data Documentation | https://help.rainforestqa.com/docs/using-test-data |
| Built-In Data Reference | https://help.rainforestqa.com/docs/built-in-data |
