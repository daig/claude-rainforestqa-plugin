# Static Data

Learn how to share a single, unchanging value across multiple tests.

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

Using static data, you can store and share a single, unchanging value across multiple tests. For example, you might define a placeholder called <code>test\_credit\_card\_number</code> that is replaced with “4422 4422 4422 4422” during a test run. Now, whenever you insert the placeholder in a test step, your app title appears during test execution.

If you want to change the value, update the static data on the <a href="https://app.rainforestqa.com/settings/steps" target="_blank">Test Data</a> settings page in your Rainforest account.

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/MGpuwlEGLqk" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

**Note:** Variables are now called <Glossary>test data</Glossary>.

## Creating Static Data

1. Select <a href="https://app.rainforestqa.com/settings/steps" target="_blank">Test Data</a> from the Settings menu.
2. Click the Add New button to the right of *Static Data*.
3. Key in the name. Note that it should be descriptive and easily understood by your team.
4. Key in a description that explains the purpose.
5. Create your rows of static data. Note that each row is a field-value pair.

<Image alt="Adding static data values." border={false} caption="Adding static data values." src="https://files.readme.io/fc51427-Untitled_2.png" />

## Adding Your Static Data to a Test Step

1. In the step editor, click Insert Test Data to display the dynamic data menu.

<Image align="center" alt={420} border={true} caption="Inserting a placeholder into a test step." title="credit card.gif" src="https://files.readme.io/67e699e-credit_card.gif" />

2. Click any of the static data groups to reveal the choices.

<Image align="center" alt={247} border={false} caption="Selecting your static data." title="cc2.gif" src="https://files.readme.io/e040d30-cc2.gif" />

3. Select the data you want to insert.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*