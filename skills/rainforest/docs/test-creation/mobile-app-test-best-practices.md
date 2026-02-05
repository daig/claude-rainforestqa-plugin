# Best Practices

Learn best practices for iOS and Android mobile app testing.

## Creating Mobile App-Specific Tests

In most cases, web and mobile apps are fundamentally different, so you need to create app-specific tests. However, in some cases, you can—and *should*—reuse the work you’ve already done. Suppose your mobile and web apps are similar. In that case, you can duplicate the relevant web app tests and modify them for your mobile application.

<Image align="center" alt={1196} border={true} caption="Creating a native mobile app test." title="Creating a Native App.gif" src="https://files.readme.io/44bfe74-Creating_a_Native_App.gif" width="80%" />

## Creating Separate Tests for iOS and Android

iOS and Android apps are uploaded as separate builds and run on different platforms. That’s why we recommend creating individual tests for them. If there are UI differences between the builds, you should update the test steps accordingly.

## Naming Your Tests Based on the OS

When creating separate tests for iOS and Android, you should name the tests accordingly to easily differentiate them.

<Image alt={1105} border={false} caption="Naming an iOS-specific test." title="Screen Recording 2021-04-21 at 05.03 PM.gif" src="https://files.readme.io/da63d8c-Screen_Recording_2021-04-21_at_05.03_PM.gif" />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*