# How to Configure Your App for Android VM Testing

Learn the different ways to make your Android app available for testing.

## Setting Up Android Builds

Compile and export your application for testing.
**Note:** Make sure the Android <code>.apk</code> or <code>.aab</code> is compiled for x86, not ARM.

## Uploading Your Application to Rainforest

After setting up your application for testing, there are 3 options for uploading the app to Rainforest for testing:

* Uploading in-app
* Uploading via the CLI
* Uploading via a direct download link

If your app doesn’t load properly, check out <a href="/docs/troubleshooting-mobile-builds" target="_blank">Troubleshooting Mobile Builds</a>.

### Uploading Your Mobile App In-App

Rainforest allows mobile app uploads in your <a href="https://app.rainforestqa.com/settings/sites" target="_blank">Sites and Environments</a> settings.

1. Click the Settings icon (gear) in the navigation bar, then click Sites & environments.
2. Select the *Apps* tab, then click the **Add new app** button
3. Give the app a unique name.
4. Select the appropriate app type and add any URL or a direct download URL. Then, click Done.
5. Click the app you added. Then, click the Upload button.

<Image align="center" alt={1368} border={false} src="https://files.readme.io/b27ad163638f321d916db4c51532bb1d944ad4622abdf7e07a7c783d29f95e2f-Screenshot_2025-07-08_at_11.39.28_AM.png" title="Screen Recording 2021-05-21 at 03.08 PM.gif" />

<br />

### Uploading Your Mobile App via the CLI

To upload your mobile app via the CLI, install the Rainforest command-line interface. For more information, see <a href="/docs/how-to-install-the-cli" target="_blank">How to Install the CLI</a>.

1. After setup, use the following CLI command to view your list of environments:\ <code>rainforest environments --token YOUR\_TOKEN </code>
2. Use this command to view your list of sites:\ <code>rainforest sites --token YOUR\_TOKEN</code>
3. Look up the relevant site ID and environment ID using the <a href="https://app.rainforestqa.com/settings/sites" target="_blank">Sites and Environments</a> page in Rainforest.
4. Use this command to upload your app.\ <code>rainforest mobile-upload --token YOUR\_TOKEN --site-id 1234 --environment-id 5678 my\_app.apk</code>
   **Note:** Rainforest stores your app in a secure, nonpublic location.
5. Return to the **Settings** page to view your newly uploaded app.

<Image align="center" alt={949} border={false} caption="Rainforest stores your app in a secure location." title="Screen Shot 2021-05-21 at 2.44.52 PM.png" src="https://files.readme.io/295d9a9-Screen_Shot_2021-05-21_at_2.44.52_PM.png" />

### Setting Up Your Android Application File as a Direct Download Link

Use a direct download link as an alternative to uploading your app via the CLI or in-app.

1. Compile and export your application for testing.
2. Host your app somewhere that supports direct downloads. The hosted file URL must be a <a href="https://en.wikipedia.org/wiki/direct_download_link" target="_blank">direct download link</a>.
3. Click the Settings icon (gear) in the navigation bar, then click Sites & environments.
4. Select the *Apps* tab, then click the **Add new app** button
5. Give the app a unique name.
6. Select the appropriate app type and add a direct download URL. Then, click Done.

Rainforest automatically downloads and installs your Android application on our VMs from this URL when you run a mobile test.

<br />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*