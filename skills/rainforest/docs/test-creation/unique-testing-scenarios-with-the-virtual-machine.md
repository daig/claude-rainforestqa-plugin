# Unique Testing Scenarios with the Virtual Machine

Learn about different capabilities of our vitrual machines.

## Overview

This article will explain some of the unique scenarios Rainforest QA can handle when working with our virtual machine (VM). When considering what a VM can do, remember you’re interacting with an emulation of a computer system that represents what users will use to access your website or app.

## Downloading Chrome extensions

When testing with the Google Chrome browser, you may want to test the functionality of a Chrome extension. To accomplish this, we recommend creating the download step actions as a reusable snippet and inserting it at the beginning of your tests. Step-by-step instructions can be found in our [Testing a Chrome Extension](https://help.rainforestqa.com/docs/testing-a-chrome-extension) guide.

## Downloading desktop applications

Users who want to test their [desktop application](https://help.rainforestqa.com/docs/testing-desktop-application-installation) will need to [download](https://help.rainforestqa.com/docs/download-files-to-the-rainforest-vm) it before any user interaction steps. This is possible within our VMs by creating the download steps as a reusable snippet. Custom VMs with desktop applications already downloaded are available for Premium plan customers — please fill out the form [here](https://www.rainforestqa.com/talk-to-sales) if you are interesting in learning more

## Navigating between tabs and windows

The VM allows you to open multiple tabs and browser windows. Use the **Navigate** action and open a new tab to a specified URL or use the **Click** action to open a second window in incognito mode to interact with during the same test. This is useful when testing the interactions between admin and end users in your application, both sides of your websites chat feature, downloading a file from one tab and uploading in another, or any other two-sided exchanges.

## Interacting with emails

Rainforest QA offers our own email system for testing sending/receiving email functionality. Users are also able to access all email platforms that are accessible via a website. From within the VM you can open an email and download attachments, click magic links, and observe specific content is visible. In our [Using Test Emails](docs/how-to-review-test-emails) article we cover how our email service works and the different customization methods you can utilize.

> 📘 Example
>
> The following GIF is using our emails and inboxes to create an email address and navigating to the inbox in a new tab to retrieve an activation code.

<Image align="center" alt={1229} border={false} caption="Copying a dynamic code from a Rainforest inbox" title="Pulling a code from a random inbox to use in a test.gif" src="https://files.readme.io/65a0f8c-Pulling_a_code_from_a_random_inbox_to_use_in_a_test.gif" />

## Uploading/downloading files

Add a download action and upload the file directly to the test steps to use it within the virtual machine. Learn more [here](https://help.rainforestqa.com/docs/download-files-to-the-rainforest-vm).

You can also create steps to download files from an online file storage site (e.g., Dropbox, Google Drive, etc.) to the VM to then interact with those files as needed within your application.

To download a file and upload it to your app:

1. Navigate to the URL where the file is stored
2. Click to download the desired file
3. Wait for the file to complete the download process
4. Navigate to where you would like to upload the file
5. Click the Downloads folder
6. Select the file you would like to upload

<Image align="center" alt={1375} border={false} caption="Downloading a PDF file" title="Downloading:uploading a pdf file part 1.gif" src="https://files.readme.io/c2a7201-Downloadinguploading_a_pdf_file_part_1.gif" />

Please reach out to our team at [support@rainforestqa.com](mailto:support@rainforestqa.com) if you need help creating or troubleshooting your test.

## Drag-and-drop functionality testing

Use our **Drag and Drop** action to test scenarios that download a file, and then drag it to an upload source such as DocuSign or Google Sheets.

This action can also be used to test signing a document by using the following steps once you are at the point of signing:

1. Add the **Drag and Drop** action to your test
2. The first screenshot needs to be on either the left or right side of where you need the signature
3. The second screenshot will need to be on the opposite side to create the ‘signature’
4. Use **Click** actions to accept the signature and continue on with testing

<Callout icon="📘" theme="info">
  When taking the screenshots of the left and right sides, ensure you provide enough context around the area for our Automation Service to select the correct area. Refer to our [Screenshot Best Practices](https://help.rainforestqa.com/docs/screenshot-best-practices) guide to learn more.
</Callout>

<Image align="center" alt="Using Drag and Drop actions to simulate a signature" border={false} caption="Using Drag and Drop actions to simulate a signature" src="https://files.readme.io/c5581da-Screen_Recording_2023-04-25_at_12.32.47_PM.gif" />

## Using preloaded image files

If you need to perform an action like accessing an image file to upload within your test, our VMs come with stock images already available within the Pictures folder.

To do this:

1. Click on your area where you would like to upload the image
2. For Windows, click Pictures. For MacOS, you can find jpeg files under Documents
3. Click the desired image
4. Press “Open”

<Image align="center" alt={1233} border={false} caption="Uploading a preloaded file" title="Uploaded a preloaded file from the VM.gif" src="https://files.readme.io/b22822a-Uploaded_a_preloaded_file_from_the_VM.gif" />

## Testing 3rd party services

Accessing 3rd party services like chatbots, Salesforce, and Shopify allow you to test the full functionality of your user flows. Within the test, use the **Navigate** action to open a new tab for the service you are trying to test and log in. From there the testing is the same as if it was your own app.

<Callout icon="🚧" theme="warn">
  Due to limited control over security measures, some tasks, like [Captcha](https://help.rainforestqa.com/docs/testing-captcha) (that cannot be disabled) may require these tests to be run through our [Tester Community](https://help.rainforestqa.com/docs/testing-with-the-tester-community). If possible, you may be able to provide a list of our [IP Addresses](https://help.rainforestqa.com/docs/which-ip-addresses-do-rainforest-tests-come-from) for whitelisting, or change the proxy settings from within the VM.
</Callout>

<hr />

*If you have any questions, reach out to us at[support@rainforestqa.com](mailto:support@rainforestqa.com).*