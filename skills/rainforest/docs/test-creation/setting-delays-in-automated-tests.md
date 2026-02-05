# How to Set Delays in Automated Tests

Learn how to set delays between actions in automated Rainforest tests.

<HTMLBlock>
  {`
  <style>
  img {
    object-fit: contain;
  }
  .figure-shadow img {
    -webkit-filter: drop-shadow(5px 5px 5px #363636);
    filter: drop-shadow(5px 5px 5px #363636);
  }
  .figure-border img {
    border: 1px solid #363636;
  }
  </style>
  `}
</HTMLBlock>

Rainforest allows you to add delays between each action of your automated tests. This can help avoid using excessive wait actions for pages that frequently take some time to load or update content.

After an action executes, the test waits before starting the next step. New tests have a 2-second built-in delay between steps. Existing tests have no delay, so your test continues to function as before.

While previewing in the <Glossary>Visual Editor</Glossary>, we indicate which action the <Glossary>Automation Service</Glossary> is currently executing. If the action takes longer than 20 seconds to complete, we warn you that the step is likely to fail while continuing to look for the element for up to 2 minutes.

<figure class="figure-shadow">
  <img src="https://files.readme.io/a151fc3-customize_delay.png" alt="Customize Delay Settings" />

  <figcaption>Customize Delay Settings</figcaption>
</figure>

## How to Set Delays between Actions in Automated Tests

1. Open a test in Rainforest.
2. Click the Settings icon (gear) in the upper right-hand corner of the page.
3. Click the “Change Delay” link in the *Delay between actions* section.
4. Adjust the slider as desired to increase or decrease the delay (in seconds).
5. Click the Back button in the upper left-hand corner to save your changes.

> 👍 Delays in Embedded Tests
>
> Reusable Snippets have their own delay setting and don’t inherit the parent test’s settings.
>
> Final actions in a test aren’t generally followed by a delay. However, suppose the final action in an embedded test is *not* the final action in the parent test. In that case, it’s followed by a delay defined by the Reusable Snippet.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*