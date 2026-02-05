# How to Change Environments

How to test with different environments in the Visual Editor.

When creating a Rainforest test with the <Glossary>Visual Editor</Glossary>, tests run in the default environment for the selected site. You might need to preview a test in a different environment. Maybe the appropriate code isn’t in the current environment yet, or you want to test something in an environment where tests are not normally run. For more information, see <a href="https://help.rainforestqa.com/reference/post-environments" target="_blank">Create a new environment</a> in our API Reference.

## Changing Your Environment

1. Open the Visual Editor test.
2. Select the URL in Step 1 (*Start at*).
3. In the *Starting URL*modal, select the new environment.
4. Click the Submit button.

The *Start at* URL is updated with the new environment URL. In addition, *Environmental ID* and environmental variables are updated.

<Image title="visual_editor_environment_switch.gif" alt={1512} width="80%" border={true} src="https://files.readme.io/e104723-visual_editor_environment_switch.gif">
  Changing environments.
</Image>

> 🚧 The Updated Environment Is Not Saved
>
> Any changes you make to the environment are only available for the current editing session. Once you exit the test, the environment reverts to its default. However, if you save your test, all edits are preserved, except for the environment.

> 📘 Reusable Snippets Open in the Parent Environment
>
> If you open a Reusable Snippet when the environment of its parent has been updated, the embedded test inherits the new environment.

## Reviewing a Test from a Run

When you access a test from a run, it uses the environment you set. For example, if the default environment is Staging, but you ran the test in production, the test opens with Step 1 (*Start at*) using the production URL, environmental IDs, and variables.

<hr />

*If you have any questions, reach out to us at[support@rainforestqa.com](mailto:support@rainforestqa.com).*