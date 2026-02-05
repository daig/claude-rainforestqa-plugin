# How to Debug Automation Results

Learn how to troubleshoot your tests using Automation results.

## Overview

The run page makes it easy to quickly review and take action on failures. You can see key details for quick failure assessment while still allowing you to dig deeper when needed with things like comparison match and provided logs. The page also shows self-healed blocks directly on the run page allowing you to make a more informed decision about whether it’s necessary to jump to the video and full step list in the editor.

## Reviewing a Failed Step

From the run page, click on a failed test's row to view details on why the test failed. Expanding the failure shows a detailed view with the following information:

* Screen during failure: the screen searched during the failing step
* Compare match: compare the target element to the closest match found
  * To accept the closest match found, click **Set as target...** and crop and review to save the changes to the step.

To take a closer look, click **Open** to view the test result in more detail or make additional changes outside of the failed step.

<Image align="center" border={true} src="https://files.readme.io/13fd9164f23d38c8ddfb9974263c6d6f7145aa324dbe0b8971045ea891ad7488-Zight_Recording_2024-12-05_at_02.31.21_PM.gif" className="border" />

## Image Comparison and Update

For failed steps, you can investigate further by comparing the target and closest-matched images.

1. Click *Compare match* on the expanded test failure.
2. Use the *Swipe* or *Layered* options to determine whether the closest match can be used.
3. When you determine what changes must be made, make the appropriate changes to the test.

<Image align="center" alt="Comparing image differences." border={true} caption="Comparing image differences." src="https://files.readme.io/46dcea89690e681544bee57637eee8eb18dd7cb76ebfbcff4c2f07cc618ccb15-Zight_Recording_2024-12-05_at_02.37.23_PM.gif" />

## Test Run Times

By clicking 'Timeline' you will be able to see the stages of each test within your run. Your run will only complete as quickly as the slowest test, this view is helpful to identify which individual tests were delayed because of concurrency limits, test data, or because they were too long.

<Image align="center" alt="Timeline View" border={false} caption="Timeline View" src="https://files.readme.io/1bd967b8bf803f1a0c22400008af35b472240f993f67bb11959b45ef50c5fac0-image.png" />

### States

1. **Preparation:** This includes two main steps. 1. Work done on the Rainforest side to set up the run. this is usually done in a few seconds. 2. Time needed to call a webhook that’s set up on your environment and receive a response. If the time needed to get a response back from your webhook takes a significant portion of your run time, we recommend you look at options to optimize performance.
2. **In queue:** Any of the following causes can leave your test “in queue” but fortunately each can be fixed:

   1. [Concurrency limit:](https://help.rainforestqa.com/docs/managing-the-concurrency-limit) The Concurrency Limit on the [Global Settings](https://app.rainforestqa.com/settings/global) page allows you to control this number, which helps prevent server overloads. Upping your capacity and raising your concurrency limit will speed up future runs.
   2. [Reusable test data:](https://www.notion.so/Duration-insights-pt-1-help-center-info-1cabc39a733380869b50c38c325619c0?pvs=21) Marking dynamic data as reusable can significantly impact your test result time. Reusing data creates a gate system of “One out, one in” for your dynamic data. Adding more data to the CSV of test data will speed up any tests that were effectively rate limited by the lack of sufficient data.
   3. Obscure VM types: Most of the time Rainforest has plenty of VMs standing by, but if many runs are kicked off on less common platforms (platforms other than Chrome, Firefox, Safari, Edge) at the same time, it can leave some tests in the queue for a few minutes.
3. **Execution:** This is the time actually taken for automation or the testers to evaluate your test. To improve speed, cut back on the length of your tests. We recommend keeping automated tests under 100 steps and tester community tests under 20 steps.

### FAQ

1. **Why were my tests in queue for so long?**

   99% of the time the answer is concurrency limits or reusable test data without sufficient test data for all the tests being run. Check out those pages in settings first. Concurrency limits impact all tests, and reusable test data will just impact any tests with those data included.
2. **Why can’t I see in progress runs?**

   Unfortunately we don’t show this visualization until all jobs are complete so we can calculate the time spent in different states correctly. If you have an in progress run that’s taking an unexpectedly long time, please reach out to support.

## Test Retries

Sometimes, tests fail due to reasons including network, load, and intermittent bug issues. The Test Retries feature allows you to automatically rerun failed automation tests up to 3 additional times to attempt to pass the test. For more information on this feature, see <a href="https://help.rainforestqa.com/docs/test-retries" target="_blank">Test Retries</a>

## The Site Can’t Be Reached When Navigating to the Test URL

If you find the Rainforest virtual machine can't reach your website, make sure to whitelist all Rainforest IP addresses. See [Which IP Addresses Do Rainforest Tests Come From?](which-ip-addresses-do-rainforest-tests-come-from)  for more information.

<Image align="center" alt={1580} border={true} caption="Example of a blocked IP address." title="Screen Shot 2021-04-13 at 2.51.26 PM.png" src="https://files.readme.io/8b212e4-Screen_Shot_2021-04-13_at_2.51.26_PM.png" width="80%" />

## Troubleshooting with HTTP, Browser, and Video Logs

With *<Glossary>HTTP</Glossary>* logs, you can view all HTTP traffic that passed to and from each Rainforest virtual machine (VM) during a test. Use the logs to examine request interruptions at the network level and see the order in which HTTP requests were made.

To view a test’s HTTP logs, browser logs, or a recording of the video results:

1. Click the *Open* button on the test's row on the run page
2. Click the 3-dot icon at the top right of the page.
3. Select “HTTP Logs,” “Browser Logs,” or “Video” to download the relevant file.

View the HAR and browser files in your text editor of choice, using <a href="http://www.softwareishard.com/har/viewer/" target="_blank">this recommended tool</a> or <a href="https://chrome.google.com/webstore/detail/http-archive-viewer/ebbdbdmhegaoooipfnjikefdpeoaidml?hl=en" target="_blank">Google Chrome extension</a>.

<Image align="center" alt="Getting HTTP logs for troubleshooting." border={true} caption="Getting HTTP logs for troubleshooting." src="https://files.readme.io/705a093-Screen_Shot_2023-10-19_at_5.21.45_PM.png" />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*