# How to Debug Tester Community Results

Learn how to examine tester community results at a detailed level.

## Tester Mouse Tracking, Video, and Rating

Clicking into an individual tester’s result provides detailed information on the step result.

<Image align="center" alt={1414} border={false} caption="Clicking into an individual tester’s step result." title="5.png" src="https://files.readme.io/1ddf5b9adc3b99b7a12c5c4a0d77875e3d8e1220c64d6d521e0965a58c14be8c-Screenshot_2024-12-06_at_11.00.39_AM.png" width="80%" />

* Use the Up and Down arrow keys to jump between steps in the video.
* Use the Right and Left arrow keys to switch between different testers in the same step (if available).
* Select the *Screenshot* tab to see a screenshot of the view when the tester answered “Yes” or “No.”
  **Note:** To toggle mouse tracking, click the eye icon in the bottom left-hand corner. When mouse tracking is enabled, you see how the tester moved and clicked the mouse.
* Select the *Video* tab to see a video playback of what the tester did in this step.
* We encourage you to rate the tester by choosing “Helpful” or “Not helpful” on the right-hand side of the page.

## The Site Can’t Be Reached When Navigating to the Test URL

In this case, you may find that the site can’t be reached. Make sure to whitelist all Rainforest IP addresses. See

<br />

[Which IP Addresses Do Testers Come From?](which-ip-addresses-do-rainforest-tests-come-from)   for more information.

<Image align="center" alt={1580} border={true} caption="A blocked IP address example." title="Screen Shot 2021-04-13 at 2.51.26 PM.png" src="https://files.readme.io/8b212e4-Screen_Shot_2021-04-13_at_2.51.26_PM.png" width="80%" />

## HTTP, Browser Logs and Video for Troubleshooting

With *<Glossary>HTTP</Glossary>* logs, you can view all HTTP traffic passing to and from each Rainforest virtual machine (VM). Use the logs to examine request interruptions at the network level and see the order in which HTTP requests were made. Additionally, the individual tester browser log is available for viewing and download.

### Viewing a Tester’s HTTP and Browser Logs and Video

1. Click the test’s run results.
2. Click the result for an individual tester.
3. Hover over *Logs and Recordings*.
4. Select one of the following to view or download test information:

* View the tester’s HTTP request log
* Download the tester’s browser log
* Download the tester’s video

<Image align="center" alt={1076} border={true} caption="Viewing a tester’s HTTP logs." title="1.gif" src="https://files.readme.io/1efb7a893e3364ba2ddebff6820b409127cab2031262d392fa08cc8ce3e8f874-TC_results.gif" width="80%" />

### Downloading the HAR Logs for Tester Community Results

1. Select the test’s run results.
2. Select the result of an individual tester.
3. Hover over Logs and Recordings.
4. Click “View tester’s HTTP request log”
   The URL is similar to:
   `https://harviewer.rainforestqa.com/preview.html?path=...`
   Log will open in new tab
5. From the HAR viewer URL, copy everything after <code>path=</code>.
6. Paste the URL into a decoder, such as the one found <a href="https://meyerweb.com/eric/tools/dencoder/" target="_blank">here</a>.
   This gives you the URL of the HAR file.

### Downloading the Browser Logs for Tester Community Results

1. Select the test’s run results.
2. Select the result of an individual tester.
3. Hover over Logs and Recordings.
4. Click "Download tester's browser log"
5. The URL is similar to:
   `https://nafta-prd.s3.amazonaws.com/...`
   Log will open in new tab.
6. Copy the entire URL and past into text editor such as <a href="https://codebeautify.org/jsonviewer" target="_blank">here</a>.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*