# Best Practices

Learn best practices for running tests with the Automation Service.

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

## Running Tests on One Web Browser

Run automated tests with the browser they were created on. Since our Automation Service relies on screenshot matching, the tests are optimized for a single browser. Note that the *<Glossary>Tester Community</Glossary>* can run these tests using multiple browsers.

## Grouping Tests by Browser

Group each browser’s tests into a separate <Glossary>Run Group</Glossary>. This ensures the tests only run using the browser they were created for.

## Capturing Quality Screenshots

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/LEFVQOQJTGk" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

### Capture Small, Precise Screenshots

Capturing a more focused, smaller screenshot reduces test brittleness and maintenance. A more focused screenshot ensures that the element can still be matched if there are changes to the surrounding areas. The automation service scans for a 95% pixel match to pass the step with a visual match. This allows for some flexibility for minor pixel differences, but small differences may not be detected so precise screenshots are key.

### Capture Unique Screenshots

Reduce “flakiness” by capturing unique UI elements. If an element or text appears multiple times on one page, capture a unique screenshot by including surrounding areas to differentiate the elements.

## Capture Hover Elements

For elements you need to hover over, capture them while they’re in a *nonactive* state to ensure the hover behavior is recorded.

To capture a screenshot of an element that only appears during a hover, use the Preview Actions button. Doing so makes the automation agent hover for you to capture the screenshot of the following action.

## Assign Effective Element Names

If you choose to run your tests with the <Glossary>Tester Community</Glossary>, the testers rely on element names as descriptors for the test steps.

## Add Wait and Observe Actions

The automation agents might execute an action faster than a page can load. Reduce flakiness by adding strategic slow-downs with the *Wait* action or *Observe* action. Doing so ensures the element appears before the test can continue.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*