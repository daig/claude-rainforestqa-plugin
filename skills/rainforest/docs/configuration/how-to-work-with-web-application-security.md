# How to Work with Web Application Security

Learn how to address security issues that prevent Rainforest from accessing your test site.

When testing, you might discover one or more levels of security restricting access to your staging site. Following are some things you can check.

## IP Access Controls

Make sure to whitelist the Rainforest IP addresses. For more information, see <a href="/docs/which-ip-addresses-do-rainforest-tests-come-from" target="_blank">Which IP Addresses Do Rainforest Tests Come From?</a>

## HTTP Basic Auth

Add a step to every test to provide testers with login credentials. Alternatively, you can configure your test URL to include the username and password:

> https: //username:[password@www.sitename.com](mailto:password@www.sitename.com)

## Custom Authorization Layer

Create a standalone test directing users to sign in with a username and password and use it as a Reusable Snippet in other tests. Doing so saves time.

You have two options:

* Write the login credentials as static values. Keep in mind that all users must log in to the same test account.
  **“In the email field, enter [testaccount@myapp.com](mailto:testaccount@myapp.com), and in the password field, enter password1.”**
* Create multiple test accounts and set up the login credentials as <a href="/docs/dynamic-data" target="_blank">dynamic data</a>. This way, when your tests execute in parallel, each tester logs in with credentials. This is a great way to avoid concurrency issues.

## SSL Certificates

Create a valid SSL cert via <a href="https://letsencrypt.org/" target="_blank">Let’s Encrypt</a>.

<hr />

\*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).