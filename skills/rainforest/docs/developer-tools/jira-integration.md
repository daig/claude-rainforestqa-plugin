# Jira

Learn how to set up issue tracking in Jira for Rainforest tests.

<HTMLBlock>
  {`
  <style>
  .cm-s-neo {
    white-space: break-spaces;
    word-break: break-word;
  }
  </style>
  `}
</HTMLBlock>

Rainforest supports using Jira to automatically create a ticket when a test fails. This document walks through step-by-step instructions to set up your Jira integration.

> 👍 Required Jira Fields
>
> To post issues to Jira, you must enable the following fields for your project:
>
> * Issue Type
> * Summary Description
>
> **Note:** No other fields can be marked as required.

<Embed url="https://www.youtube.com/watch?v=KhAun5_pZAk" title="Rainforest Training - Setting Up Jira Issue Tracking" favicon="https://www.youtube.com/s/desktop/7e7d28fa/img/favicon.ico" image="https://i.ytimg.com/vi/KhAun5_pZAk/hqdefault.jpg" provider="youtube.com" href="https://www.youtube.com/watch?v=KhAun5_pZAk" html="%3Ciframe%20class%3D%22embedly-embed%22%20src%3D%22%2F%2Fcdn.embedly.com%2Fwidgets%2Fmedia.html%3Fsrc%3Dhttps%253A%252F%252Fwww.youtube.com%252Fembed%252FKhAun5_pZAk%253Ffeature%253Doembed%26display_name%3DYouTube%26url%3Dhttps%253A%252F%252Fwww.youtube.com%252Fwatch%253Fv%253DKhAun5_pZAk%26image%3Dhttps%253A%252F%252Fi.ytimg.com%252Fvi%252FKhAun5_pZAk%252Fhqdefault.jpg%26key%3Df2aa6fc3595946d0afc3d76cbbd25dc3%26type%3Dtext%252Fhtml%26schema%3Dyoutube%22%20width%3D%22854%22%20height%3D%22480%22%20scrolling%3D%22no%22%20title%3D%22YouTube%20embed%22%20frameborder%3D%220%22%20allow%3D%22autoplay%3B%20fullscreen%22%20allowfullscreen%3D%22true%22%3E%3C%2Fiframe%3E" />

## Setting Up a Jira Integration with Rainforest

Configuring a Jira integration with Rainforest takes place in two phases:

1. [Set up a Rainforest Application link in Jira](#setting-up-a-rainforest-application-link)
2. [Configure Jira in Rainforest](#configuring-jira-on-the-rainforest-integrations-page)

## Setting Up a Rainforest Application Link in Jira

Before you can set up Rainforest as an application link, you need Jira admin access. If you do not see application links in your Jira instance, contact your Jira admin to request access.

1. From Jira’s main view, click the Settings icon (gear) and select “Products” in the modal.

<Image title="jira2-1.png" alt={742} src="https://files.readme.io/e28dfb8-jira2-1.png">
  Jira’s Settings modal.
</Image>

2. Click “Application links” in the left sidebar.

<Image title="Screen Shot 2021-09-13 at 1.02.49 PM.png" alt={919} src="https://files.readme.io/570d841-Screen_Shot_2021-09-13_at_1.02.49_PM.png">
  Selecting “Application links.”
</Image>

3. In the code sample below, click the clipboard icon to copy the URL.

```
https://www.rainforestqa.com/
```

4. Click the Create new link button.\
   **Note:** You might see an error stating, “No response was received from the URL you entered.” Ignore it and proceed with the configuration.
5. Enter a name for the application, leave all other fields on the popup blank, and click Continue.

<Image title="Screen Shot 2021-09-13 at 2.08.44 PM.png" alt={444} src="https://files.readme.io/6eab17b-Screen_Shot_2021-09-13_at_2.08.44_PM.png">
  Enter an Application Name and select Continue.
</Image>

6. In the list of application links, click the pencil icon to the right of your link to edit.
7. Select “Incoming Authentication.”

<p id="consumer_key" style={{ marginTop: "-1em", visibility: "hidden" }} />

8. In the code sample below, click the clipboard icon to copy the consumer key.

```
WjEUyzd78JaUeGgYWrDZNw
```

9. Paste the key into the <em>Consumer Key</em> field and press Enter.
10. Enter a consumer name.

<p id="public_key" style={{ marginTop: "-1em", visibility: "hidden" }} />

11. In the code sample below, click the clipboard icon to copy the public key.

```
-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA4edeTLpAi2vLpOPYMtyN53RktN8qIMXNuSacUJazjiBRCIfOmbm1zIlxTvTKnHN+eEWhTSbJzEobA16lBQnB4qmQL0sNmkUPrYHhAytyvBy1rcK1RWIe5ak1Je0opHx9D3QvVIKyOoRsL5trfOV91znPrO69PVNci+X/z2fEWeZSnLdqEG75KgVdQzGaaSGIo5DFz66WBG0RmCsFMTYrsi1ZhmFBLjiD7wXFJj76KF5nQpTeNJq1Grpy/QXg+vt65u0TPrq+6wa3TLOJCEX8VT5eNtfqUmWT3Bka6YOzs7UJQu2lIFIagQmbtj/Fs5lkVa2O5Escv0vP2gAGqiFjWwIDAQAB

-----END PUBLIC KEY-----
```

12. Paste the key into the <em>Public Key</em> field and press Enter.
13. Click the Save button.

## Configuring Jira on the Rainforest Integrations Page

1. Go to your <a href="https://app.rainforestqa.com/settings/integrations" target="_blank">Rainforest Settings > Integrations Page</a> and start a new Test Failure integration.
2. Enter the project key from your project (found in the Key column in the main Jira view).
3. Key in your Jira project’s URL.

<Image title="Screen Shot 2021-06-16 at 5.23.26 PM.png" alt={1864} src="https://files.readme.io/a80b8f6-Screen_Shot_2021-06-16_at_5.23.26_PM.png">
  Jira test failure integration.
</Image>

4. In the <em>OAuth Server URL</em> field, key in the URL for your Jira project again.
5. Click the Approve Access button.\
   **Note:** You must be logged in as an administrator in Jira and Rainforest.
6. Click the Allow button on the next page.
7. On your Rainforest **Settings** page, click Test in your Jira integration to ensure there are no errors.\
   **Note:** Clicking “Enable manual error reporting” allows you to submit an error to Jira while viewing it in the Rainforest UI.

<Image title="Screen Shot 2021-06-16 at 5.25.02 PM.png" alt={1866} src="https://files.readme.io/a3d2ec3-Screen_Shot_2021-06-16_at_5.25.02_PM.png">
  Enabling manual error reporting.
</Image>

<em>Oauth Server URL</em> is often the same URL as your Jira integration’s URL.

For the <em>Request Token Path</em>, <em>Authorization Path</em>, and <em>Access Token Path</em> fields, key in the path only; you do not need to include a fully qualified URL.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*