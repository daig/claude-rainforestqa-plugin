# Private SMS Numbers

Learn how Private SMS Numbers can help with use cases such as two-factor authentication.

With Private SMS, you can purchase a pool of dedicated SMS numbers and associated inboxes to use as test data—or placeholders—in your tests. These are unique, static numbers that are not shared with other clients. Customers are free to use the numbers as they wish.

Private SMS can help with use cases such as two-factor authentication. Let's say a tester must enter an authentication code before they can test your application. Instead of using their own mobile number, they specify one of your private numbers.

## How to Use Private SMS Numbers

If you'd like to use this feature, talk to our Support team. Once private SMS numbers are provisioned, you can access the list of phone numbers from <a href="https://app.rainforestqa.com/settings/steps" target="_blank">Settings > Test Data</a>. Moreover, you can download the list in `.csv` format.

There are two ways to use Private SMS:

1. Randomly pick a number from your account's private pool using the <code>{`{{private_sms.inbox}}`}</code> placeholder.

<Image alt="The private_sms.inbox placeholder in the test data menu" border={false} caption="The private_sms.inbox placeholder." title="Screen_Shot_2018-02-15_at_4.22.17_PM.png" src="https://files.readme.io/c8fc974-Screen_Shot_2018-02-15_at_4.22.17_PM.png" />

2. Pick a number by using the placeholders <code>{`{{private_sms.inbox()}}`}</code> and <code>{`{{private_sms.number()}}`}</code> to access the inbox and the actual phone number. Key in the number between the parentheses in the inbox () and number () fields.

**Note:** You can upload the numbers as test data via `.csv`. For example: <code>{`{{private_sms.inbox({{file.column}})}}`}</code> uses the CSV file "file" and the column "column." The column contains the list of numbers.

<Image alt="Using a Private SMS number with dynamic data" border={false} caption="Using a Private SMS number." title="Screen_Recording_2018-01-12_at_05.39_PM.gif" src="https://files.readme.io/b33d5b0-Screen_Recording_2018-01-12_at_05.39_PM.gif" />

## Enabling Private SMS for My Account

If you want to learn more about Private SMS or are interested in enabling the feature for your account, we're here to help. For information about other test data we offer, check out our [Using Test Data](https://help.rainforestqa.com/docs/using-test-data) page.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*