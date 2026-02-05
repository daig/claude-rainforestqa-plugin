# Authentication

All authenticated endpoints require you to pass in a `CLIENT_TOKEN` header, containing your API key.

![Rainforest Settings Integrations page showing API token field and Rotate Api Token button](https://files.readme.io/6fb934a-0b6f83e-Screen_Shot_2021-06-16_at_5.18.22_PM.png)

## Example Request

```bash
curl -X GET "https://app.rainforestqa.com/api/1/tests" \
  -H "CLIENT_TOKEN: your_api_token_here"
```

## Getting Your API Token

Generate your API token on the [Integrations](https://app.rainforestqa.com/settings/integrations) section of the settings page.

> **Note**
>
> Rainforest does not store your API token, and we cannot recover it if it is lost. Store it safely.
