# Setting Your Default Platforms and Browsers for Testing

Learn how to select the platforms you use most often.

<HTMLBlock>
  {`
  <style>
  .responsive-embed-container {
  	position:relative;
  	overflow:hidden;
  	padding-bottom:56.25%;
  	height:0;
  	max-width: 100% !important;
  }
  .responsive-embed-container iframe, .responsive-embed-container object, .responsive-embed-container embed {
  	position:absolute;
  	left:0;
  	top:0;
  	height:100%;
  	width:100%;
  }
  </style>
  `}
</HTMLBlock>

## Overview

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe src="https://www.loom.com/embed/f610ad3f8a6149209ab4a25ee9709e97" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;"></iframe>
  </div>
  `}
</HTMLBlock>

The Platforms page shows all available browsers and platforms that you have access to. Moreover, it allows you to determine which are set as the default.

Selecting a platform as the default means it is automatically chosen for executing tests. You can override this at the test and run group level. However, if you have a standard browser you always use, we recommend setting it here.

To get to the **Platforms** page, click the Settings icon (gear) in the navigation bar, then click Platforms.

<Image alt={1158} border={false} caption="Setting your default platforms." title="Screen Shot 2021-05-25 at 4.28.10 PM.png" src="https://files.readme.io/da48286-Screen_Shot_2021-05-25_at_4.28.10_PM.png" />

## Platform Types

Platforms are grouped by the following types:

* **Desktop Browsers.** VMs with browsers running on standard desktop operating systems such as Windows and macOS.
* **Mobile Platforms.** VMs or devices running Android or iOS.
* **Other Platforms.** Miscellaneous VMs, including Microsoft Office.

Each platform lists the following information:

* **Default.** If checked, the platform is used to run the test without having to select it.
  Note that if there are specific platforms you always run tests with, ensure that those platforms are selected.
* **Icon.** The image that represents the platform or browser throughout the Rainforest application. Any time you see this icon, hover over it to display details about the browser.
* **Platform.** Details about the platform or browser.
* **Version.** Details about the platform or browser’s version.
* **OS Version.** The operating system (OS) the platform or browser runs on.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*