# Using Branching to Approve Self-healing Test Updates

# Overview

Use [branching](https://help.rainforestqa.com/docs/using-branching) to create an approval system for tests that include any self-healing snippets.

By default, all tests will be self-healed automatically. If you want to implement an approval process, you can create a branch and start a run on the branch to review any proposed changes. Branching is also supported by the API and the CLI, so you can still kick off your tests programmatically.

<Image align="center" border={false} src="https://files.readme.io/ae1aa48-Screenshot_2024-05-01_at_3.53.35_PM.png" />

# How it works

1. Create a test containing a [self-healing snippet](https://help.rainforestqa.com/docs/how-to-generate-self-healing-tests).
2. Create a [branch](https://help.rainforestqa.com/docs/using-branching).
3. Kick off a run on that branch.
   * If any test is self-healed, the changes will be applied to this branch only, not to your main version.
   * You can run as many times as you like and edit things manually until you’re happy with the new version of the test.
4. Do a final review where you can see all the changes that will be applied.
5. Click the ‘Merge’ button. All self-healed test changes are now live on the main branch.

# Generating self-healing tests best practices

Visit [this article](https://help.rainforestqa.com/docs/self-heal-best-practices) to learn more.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*