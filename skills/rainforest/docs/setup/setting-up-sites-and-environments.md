# Setting Up Sites and Environments

Learn how to manage your test environment in Rainforest settings.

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

Use the <a href="https://app.rainforestqa.com/settings/sites" target="_blank">Sites and Environments</a> page to configure the websites and applications you want to test and the environments to use, such as Dev, QA, Staging, and Production.

<HTMLBlock>
  {`
  <div class="responsive-embed-container">
    <iframe width="560" height="315" src="https://www.youtube.com/embed/yooTT4Z52V4" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  `}
</HTMLBlock>

To get to the **Sites and Environments** page, click the Settings icon (gear) in the navigation bar. Then, click Sites.

<Image alt={1085} border={false} caption="The Sites and Environments page." title="Screen Shot 2021-05-17 at 5.13.55 PM.png" src="https://files.readme.io/460e7ae-Screen_Shot_2021-05-17_at_5.13.55_PM.png" />

## Environments

Environments are the stages along a deployment pipeline. Often, they’re named *Dev*, *QA*, *Staging*, and *Production*. When you run a group of tests, they execute using one environment. Each environment can optionally have a [webhook](using-webhooks) .

### Adding an Environment

1. Click “+ New Environment.”
2. Key in the environment name.
3. Key in the webhook URL. (Optional)
4. Click the Create button.

**Note:** When you add an environment, it’s available to every site.

### Deleting an Environment

1. Select the environment.
2. Click the trash can icon in the pop-up.

## Sites

Sites are your web projects and web apps. The term also applies to static websites with different domain names or subdomains, such as *[www.yourcompany.com](http://www.yourcompany.com)* and *blog.yourcompany.com*. Every site has a URL for each environment.

### Adding a Site

1. Click “New Web Site.”
2. Key in the site name.
3. Key in the default URL.
4. Click the Create button.

**Note:** Each site displays a separate entry for every environment and defaults to the URL you provided.

### Changing the URL for an Environment

1. Click the Edit icon (pencil).
2. Update the URL.
3. When you are ready, click Done.

### Setting a Default Site

1. Click the Edit icon (pencil).
2. Click the *Make Default* link.

This site is now the default when writing new tests.

<Image alt={1600} border={false} caption="Sites and Environments examples." title="rQlpHaj8CSJ_EKcp3FzgUuvtFkD0oY1TVwrbFk8PZeJggRP7ijgkP3i1PfCRt1UZkCgwqNdQTAqXJCHnLE4dGOmFl805YqCWSB4fWjQ5QBOkYOOjEHktEy_5aUpGtNCv4OWRcm3A (1)" src="https://files.readme.io/bc8153e-rQlpHaj8CSJ_EKcp3FzgUuvtFkD0oY1TVwrbFk8PZeJggRP7ijgkP3i1PfCRt1UZkCgwqNdQTAqXJCHnLE4dGOmFl805YqCWSB4fWjQ5QBOkYOOjEHktEy_5aUpGtNCv4OWRcm3A_1" />

## Apps

Apps are similar to sites but for mobile applications. You configure them the same way as sites, with an additional *Type* component. The options include:

* iOS VM
* iOS Real Device (Deprecated)
* Android VM
* Android Real Device (Deprecated)

> 🚧 Real Device Support
>
> We’ve sunsetted our Real Device offerings and only support them for legacy customers.

For more information on mobile apps, see [Configuring Mobile Apps for Testing](configuring-mobile-apps-for-testing) .

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*