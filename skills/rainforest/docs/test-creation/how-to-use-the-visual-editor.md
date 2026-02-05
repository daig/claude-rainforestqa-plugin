# How to Use the Visual Editor

Learn how to capture UI elements, such as buttons, text fields, and text.

## Overview

Using the <Glossary>Visual Editor</Glossary>, you can create tests without any coding. A Visual Editor test is comprised of *steps*. Instead of plain-text instructions, you specify actions such as *Click* and *Navigate*. These steps tell the application how to interact with the page. For information on how to create a Visual Editor test, see <a href="/docs/how-to-create-a-visual-editor-test" target="_blank">this article</a>.

There are five areas in the editor:

* Test Information
* Steps and Actions
* Settings
* Save & Run
* Virtual Machine (VM)

<Image align="center" alt={1203} border={false} caption="The Visual Editor." title="Screen Shot 2022-11-18 at 10.58.42 AM.png" src="https://files.readme.io/7aa317c-Screen_Shot_2022-11-18_at_10.58.42_AM.png" width="80%" />

## Test Information

This area provides details on:

* Test Name
* Last Run Status
* Last Modified by

**Note:** You can change the test name anytime by clicking the name and updating.

## Steps and Actions

This is where you create your tests. As steps are added or changed, click the Preview Actions button to execute them in the VM. See the following articles for more information:

* <a href="/docs/how-to-create-a-visual-editor-test" target="_blank">How to Create a Visual Editor Test</a>
* <a href="/docs/visual-editor-test-actions-glossary" target="_blank">Visual Editor Test Actions Glossary</a>

## Test Options

These icons provide direct access to actions and functionality to support test creation and management:

* **Question Mark.** Provides access to the <a href="https://help.rainforestqa.com/" target="_blank">Rainforest Help Center</a>.
* **Clock.** Shows a test’s run history.
* **Pencil and Ruler.** If enabled, requests a <a href="/docs/using-the-test-writing-service" target="_blank">test rewrite</a>.
* **Double Boxes.** Duplicates the test.  All information and settings are copied except for run history.
* **Gear.** Opens the **Settings** page. For more information, see the <a href="/docs/visual-editor-test-settings-glossary" target="_blank">Visual Editor Test Settings Glossary</a>.

## Virtual Machine

The Virtual Machine (VM) provides a way to interact directly with the site being tested. The VM is used to capture UI elements, such as buttons, text fields, and text.

* By default, the VM location is the USA. For more information, see our <a href="/docs/executing-tests-using-specific-geolocations" target="_blank">geolocations</a> article.
* The VM automatically loads the test’s default platform.
* Update the VM to a new platform on the **Settings** page. For more information, see the <a href="/docs/visual-editor-test-settings-glossary" target="_blank">Visual Editor Test Settings Glossary</a>.
* To reload the VM, click "Reset Machine" (under the "Run Test" button).

<Callout icon="📘" theme="info">
  All virtual machines are set in the UTC time zone during preview and testing.
</Callout>

<Image align="center" alt={1409} border={true} caption="Resetting the VM after changing the platform." title="Resetvm.gif" src="https://files.readme.io/afaf8d4-Resetvm.gif" width="80%" />

## Resetting Test Data and the Virtual Machine

Some test data requires you to reset it before it can be reused. You can do this by resetting the Virtual Machine.

1. Click Reset Machine in the upper right-hand corner of the screen.
2. Click Reset Machine to reset the environment as well. For more information, see <a href="https://help.rainforestqa.com/docs/using-test-data" target="_blank">Using Test Data</a>.

## Virtual Machine Console

Use the Virtual Machine Console to see detailed information for debugging. To toggle the console open and closed:

1. Click the Console icon in the upper right-hand corner next to the Reset Machine button.
2. The Virtual Machine Console appears below and provides detailed information as the test executes.
3. Close the Virtual Machine Console by clicking the Close Console button.

<Image align="center" alt={1406} border={true} caption="Virtual Machine Console" title="vmconsole.gif" src="https://files.readme.io/5e5c4e9-vmconsole.gif" width="80%" />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*