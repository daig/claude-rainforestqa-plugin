# Creating a Mobile App Test

Learn how web and mobile app testing differ and how to reuse your work.

Rainforest supports the testing of native iOS and Android phone and tablet applications with our mobile application testing. Note that we use the terms *mobile application* and *native mobile app* interchangeably. Both refer to apps that are downloaded and installed on mobile devices. For additional context, see the following articles:

* [Supported Web Browsers and Mobile Device Specs](supported-platforms)
* [Configuring Mobile Apps for Testing](configuring-mobile-apps-for-testing)
* [How to Create a Mobile App Test](how-to-create-a-mobile-app-test)

<Image align="center" alt={1196} border={true} caption="Creating a mobile app test." title="Creating a Native App.gif" src="https://files.readme.io/f50e242-Creating_a_Native_App.gif" width="80%" />

In most cases, web and mobile apps are fundamentally different, so you need to create app-specific tests. However, in some cases, you can—and *should*—reuse the work you’ve already done. Suppose your mobile and web apps are similar. In that case, you can duplicate the relevant web app tests and modify them for your mobile application.

Mobile and web application tests are separated in the Rainforest interface since they cannot share a starting URL.

* The URL for a web browser test serves as a navigation URL for the testers.
* The URL for a mobile application test is the source Rainforest uses to access and install the application.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*