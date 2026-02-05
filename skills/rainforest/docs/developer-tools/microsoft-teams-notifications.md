# Microsoft Teams

Learn how to use Microsoft Teams to receive Rainforest run results notifications.

Use our email integration to receive notifications in Microsoft Teams for run completions, run errors, webhook timeouts, and test failures. If you prefer getting only certain notifications, you can filter them using tags and folders.

## Setting Up Notifications

1. Log in to your Microsoft Teams account.
2. Go to the channel where you’d like your notifications sent.
3. Click the More Options button (three dots), then select “Get email address.”

> 👍 Pro Tip
>
> Your IT department must enable this feature. Moreover, sending email to a channel isn’t available when using Teams as part of an Office 365 Government plan. For more information, see Microsoft’s <a href="https://support.microsoft.com/en-us/office/send-an-email-to-a-channel-in-teams-d91db004-d9d7-4a47-82e6-fb1b16dfd51e" target="_blank">help article</a>.

<Image align="center" alt={583} border={false} caption="Getting the channel’s email address." title="teams-get-email.png" src="https://files.readme.io/0b41bc0-teams-get-email.png" />

4. Copy the Teams email address.

<Callout icon="❗️" theme="error">
  Verify under advanced settings either of the below options are selected:

  * Anyone can send emails to this address

  or

  * Only email sent from these domains: app.rainforestqa.com
</Callout>

4. Navigate back to the Rainforest QA platform.
5. Click the Settings icon (gear) in the navigation bar, then select Integrations.
6. On the **Integrations** page, select “Email” from the dropdown menu next to any notification event.

<Image align="center" alt={2168} border={false} caption="Selecting “Email” in Rainforest." title="Screen Shot 2020-11-24 at 3.46.33 PM.png" src="https://files.readme.io/3004fed-Screen_Shot_2020-11-24_at_3.46.33_PM.png" />

7. Paste the Teams email address.
8. Repeat this process for each notification you want to receive.

<Image align="center" alt={578} border={false} caption="Sample notification in Microsoft Teams." title="Screen Shot 2020-11-24 at 3.47.59 PM.png" src="https://files.readme.io/f9308dd-Screen_Shot_2020-11-24_at_3.47.59_PM.png" />

## Rainforest Notification Types

* **Run Completion.** Includes a summary of the run name, when it was started, the environment, duration, and a link to all passing tests.
* **Run Error.** Informs you when any run has an error and includes a helpful message explaining the error.
* **Test Failure.** Notifies you of individual test failures and includes a link to the test and tester comments. This notification type is useful when you have a mature, stable test suite. We don’t recommend using it if you expect many individual test failures.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com) .*