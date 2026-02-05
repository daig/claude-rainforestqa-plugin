# Using Test Emails

Learn how to use and review the Rainforest QA email system.

## Overview

When creating tests, you can send an email to an [*@e.rainforestqa.com*](mailto:_@e.rainforestqa.com_) address. This feature is useful for use cases such as authorization and confirmation. Moreover, you can also use the detailed information Rainforest captures to help with debugging.

## Test Sending an Email from Your App to the User

Use <code>\{\{random.inbox}}</code> with <code>\{\{random.email}}</code> to test email verification.

**\{\{random.email}}.** This placeholder gives each of your tests a globally unique email address. It’s great for testing signup flows. Any email sent to <code>\{\{random.email}}</code> appears in its corresponding <code>\{\{random.inbox}}</code>.

**\{\{random.inbox}}.** This is a temporary, web-based email inbox similar to <a href="https://www.mailinator.com/" target="_blank">Mailinator</a>.

<Image title="Image_2017-09-29_at_9.36.05_AM.png" alt={722} align="center" src="https://files.readme.io/53ebb9b-Image_2017-09-29_at_9.36.05_AM.png">
  A \{\{random.inbox}} example.
</Image>

<Embed url="https://www.youtube.com/watch?v=KYcPNgsK2-I" title="Rainforest Training - Using Email Test Data" favicon="https://www.youtube.com/s/desktop/7e7d28fa/img/favicon.ico" image="https://i.ytimg.com/vi/KYcPNgsK2-I/hqdefault.jpg" provider="youtube.com" href="https://www.youtube.com/watch?v=KYcPNgsK2-I" html="%3Ciframe%20class%3D%22embedly-embed%22%20src%3D%22%2F%2Fcdn.embedly.com%2Fwidgets%2Fmedia.html%3Fsrc%3Dhttps%253A%252F%252Fwww.youtube.com%252Fembed%252FKYcPNgsK2-I%253Ffeature%253Doembed%26display_name%3DYouTube%26url%3Dhttps%253A%252F%252Fwww.youtube.com%252Fwatch%253Fv%253DKYcPNgsK2-I%26image%3Dhttps%253A%252F%252Fi.ytimg.com%252Fvi%252FKYcPNgsK2-I%252Fhqdefault.jpg%26key%3D02466f963b9b4bb8845a05b53d3235d7%26type%3Dtext%252Fhtml%26schema%3Dyoutube%22%20width%3D%22854%22%20height%3D%22480%22%20scrolling%3D%22no%22%20title%3D%22YouTube%20embed%22%20frameborder%3D%220%22%20allow%3D%22autoplay%3B%20fullscreen%22%20allowfullscreen%3D%22true%22%3E%3C%2Fiframe%3E" />

Review delivery by performing the following steps:

1. Navigate to <code>\{\{random.inbox}}</code>.
2. The page displays a list of all emails sent to the address in the last **30 days**.
3. Choose the email you want to investigate by clicking the Open Email button.
4. The page displays detailed information, including timestamped events.

<Image title="email.gif" alt={1121} align="center" src="https://files.readme.io/349b08e-email.gif">
  Email delivery details and timestamps.
</Image>

> ❗️
>
> Emails older than 30 days are automatically deleted from the inbox.

Use the placeholder <code>\{\{random.email}}</code> wherever a step is required to enter an email address in your app. Then, when you want to check whether the email was successfully sent, create a step to navigate to <code>\{\{random.inbox}}</code> and confirm the email is there.

You can write steps to clear the inbox. To do so:

1. Navigate to <code>\{\{random.inbox}}</code>
2. Click the Clear Inbox button

## Customizing Rainforest Email Addresses

Some testing scenarios might require the use of emails that you create, this is possible using our inbox. To create a customized email please ensure it uses the below guidelines

* The email must end in e.rainforestqa.com.
* The email can not be over 254 characters.
* The email can only contain the following: *Letters A-Z*, *Numbers 0-9*, and *Special Characters .* -\_

> 📘 Customized Email Example
>
> If you are testing a new login feature and want specific emails to track the flow: [newfeaturelogintest\_1234@e.rainforestqa.com](mailto:newfeaturelogintest_1234@e.rainforestqa.com)

## Create Multiple Unique Email Addresses

Some workflows require testing multiple email addresses in a test. For example, <code>\{\{random.email}}</code>, which is typically used to provide a test with a randomly generated email, provides a single email. However, for workflows requiring 2 or more unique email addresses, you can create a second email by combining two or more placeholders.

> 📘 Example
>
> Combine <code>random.firstname</code>, <code>random.password</code>, and “@e.rainforestqa.com” to produce
>
> **Result:** “[Rockmany2ehSMZ6@e.rainforestqa.com](mailto:Rockmany2ehSMZ6@e.rainforestqa.com)”
>
> Instruct the test to access the inbox using the URL, which in this case is:\
> [http://e.rainforestqa.com/Rockmany2ehSMZ6](http://e.rainforestqa.com/Rockmany2ehSMZ6)
>
> Append characters to create additional random emails.
>
> For example, `{random.firstname}{random.password}`[1@e.rainforestqa.com](mailto:1@e.rainforestqa.com) and `{random.firstname}{random.password}`[2@e.rainforestqa.com](mailto:2@e.rainforestqa.com).
>
> **Result:** Rockmany2ehSMZ6**1**@e.rainforestqa.com and Rockmany2ehSMZ6**2**@e.rainforestqa.com, respectively.
>
> For the inboxes use\
> [http://e.rainforestqa.com/\{\{random.firstname}}\{\{random.password}}1](http://e.rainforestqa.com/\{\{random.first_name}}_\{\{random.password}}1) and [http://e.rainforestqa.com/\{\{random.firstname}}\{\{random.password}}2](http://e.rainforestqa.com/\{\{random.first_name}}_\{\{random.password}}2).
>
> Instruct the test to access the inboxes using the URLs, which in these examples will be:\
> [http://e.rainforestqa.com/Rockmany2ehSMZ61](http://e.rainforestqa.com/Rockmany2ehSMZ61) and [http://e.rainforestqa.com/Rockmany2ehSMZ62](http://e.rainforestqa.com/Rockmany2ehSMZ62).

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*