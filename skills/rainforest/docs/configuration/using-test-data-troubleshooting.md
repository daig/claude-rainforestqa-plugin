# Troubleshooting

Learn how to troubleshoot test data exhausted errors.

## Why did my test run fail?

An error message triggers when the test data has an insufficient number of rows for all the testers.

## Where does the message appear?

If you’ve enabled notifications, Rainforest sends you an alert via email, including the error text and a link to the test run.

**Note:** To turn on notifications, update your <a href="/docs/profile-settings#managing-email-preferences" target="_blank">Profile Settings</a>.

<Image alt={1148} border={false} caption="A sample email error notification." title="1.png" src="https://files.readme.io/0280d26-1.png" />

<Image alt={1850} border={false} caption="A sample run error summary." title="2.png" src="https://files.readme.io/8fa4ed1-2.png" />

## What actions should I take?

### Add more test data.

Ensure you have enough test data for your test by calculating the number of necessary variables. For more information, see <a href="/docs/using-test-data" target="_blank">Using Test Data</a>.

> (Number of tests x number of browsers) x 6 testers

> 📘 Data Rows Calculation Example
>
> A test run contains 3 tests that utilize email login test data <code>`{{email.email_id}}`</code> on Safari, Chrome, and Firefox.
>
> **(3 Tests x 3 Browsers) x 6 Testers = 54 Data Rows**

### Exclude the affected tests from the run.

If the affected tests are not addressed or removed, the run may not complete. The variables should be updated to resolve the errors.

For more information on test data errors, see the <a href="/docs/using-test-data-faq" target="_blank">FAQ</a>.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*