# Configuring SAML SSO

Learn how to configure SAML SSO metadata to connect Rainforest to your IdP SSO for Enterprise accounts.

## Overview

> 🚧 Eligibility:
>
> Only Enterprise customers are eligible for SAML SSO configuration.

We currently only support  [IdP (Identity Provider) Initiated SSO](http://docs.oasis-open.org/security/saml/Post2.0/sstc-saml-tech-overview-2.0-cd-02.html#5.1.4.IdP-Initiated%20SSO:%20%20POST%20Binding|outline). This is where the user goes to their IdP (examples: Okta/Jumpcloud/Azure AD) and clicks on the “Rainforest” application that the IdP administrator has configured. The user then gets redirected to Rainforest and logged in.

The alternative is SP (Service Provider) initiated SSO, which is not supported. This is where the user comes to Rainforest, enters their email address, and gets redirected back to their IdP to authenticate, before being taken back to RF in a logged-in state.

## How SAML SSO works with Rainforest

To configure SAML SSO, you will have to configure your IdP to create an “application” profile with some Rainforest specific settings and assign the application profile to users in the IdP so your users can see it. After this, any user with access to the Rainforest application profile can click on Rainforest in their IdP and it will redirect them to Rainforest. If they don’t already have a user, this process will create one. Alternatively, users can be invited to Rainforest from within Rainforest settings, but the authentication is still managed by the IdP. We do not support SCIM for provisioning users.

Once you have configured an application profile in their IdP, you will have to give us the metadata file for that application profile.

## General IdP configuration

To configure the IdP application profile you will need to set one or more of the following (what fields are required and what they are called may vary depending on the particular IdP):

* ACS (Consumer) URL: `https://app.rainforestqa.com/auth/saml/callback`
* SP Entity ID: `https://app.rainforestqa.com/auth/saml/callback`
* Audience: `https://app.rainforestqa.com/auth/saml/callback`
* Recipient: `https://app.rainforestqa.com/auth/saml/callback`
* IdP Identifier ID: `https://app.rainforestqa.com/auth/saml/callback`
* SAMLSubject NameID / Application Username: `email` (this will be the field that holds the user’s email address)

We also provide this information as metadata file which can be parsed by some IdP’s. It can be accessed here: [https://app.rainforestqa.com/auth/saml/metadata](https://app.rainforestqa.com/auth/saml/metadata)

They will need to set the following attributes:

* Email - required as we use it as the username
* firstName (optional)
* lastName (optional)

If the optional attributes aren’t given, then a generic name will be generated for them.

Once you have configured an application profile in their IdP, provide the metadata file for that application profile to the Rainforest team. You should also provide the domain that will be used for the SSO email addresses.

Additionally, please let the Rainforest team know if you would like us to disable the ability to login via username and password.

# Okta IdP application configuration walkthrough

The generic SAML application configuration for Okta is documented [here](https://developer.okta.com/docs/guides/build-sso-integration/). How to use a metadata file to create an application is documented [here](https://support.okta.com/help/s/article/How-to-create-a-basic-custom-SAML-application-using-SP-metadata-file?language=en_US). The following steps show the specific configuration for Rainforest.

This is what the configuration screens look like when you’re creating the SAML application:

1. Click **Add Application**.

<Image alt="1038" border={false} src="https://files.readme.io/7514c0c-oSmS5J1k.png" title="oSmS5J1k.png" />

2. Create an integration from the **Platform**: Web and **Sign on method**: SAML 2.0.

<Image alt="1030" border={false} src="https://files.readme.io/eec59d5-wqfOUlOE.png" title="wqfOUlOE.png" />

3. Key in *Rainforest* as the **App name**.

<Image alt="1062" border={false} src="https://files.readme.io/a713ffd-OpxJOt98.png" title="OpxJOt98.png" />

4. Enter in the:

* Single sign on URL: `https://app.rainforestqa.com/auth/saml/callback`
* SP Entity ID: `https://app.rainforestqa.com/auth/saml/callback`
* Application username: `Email`
* Attribute Statements: `firstName` and `lastName`

<Image alt="1040" border={false} src="https://files.readme.io/2a5659f-CccgfU2w.png" title="CccgfU2w.png" />

5. Click the **Identity Provider metadata** link and share it with the Rainforest team.

<Image alt="1043" border={false} src="https://files.readme.io/5cc1e7d-wuVmPxsY.png" title="wuVmPxsY.png" />

# JumpCloud IdP application configuration walkthrough

JumpCloud 's official documentation can be found [here](https://support.jumpcloud.com/support/s/article/SSO-Application-Connector-Fields).

1. Select SSO on Left hand navbar, click the Turquoise blue circle.

<Image alt="546" border={false} src="https://files.readme.io/8d39c88-8tX6vBVY.png" title="8tX6vBVY.png" />

2. Select “Custom SAML App” at the bottom of the screen as the SSO application.

<Image alt="1001" border={false} src="https://files.readme.io/289a2d8-twQrwk1Q.png" title="twQrwk1Q.png" />

3. Enter the **Display Label** as Rainforest QA.

<Image alt="939" border={false} src="https://files.readme.io/9f1df06-6hxVgC2E.png" title="6hxVgC2E.png" />

4. On the SSO tab, enter in:

* IdP Entity ID: `https://app.rainforestqa.com/auth/saml/callback`
* SP Entity ID: `https://app.rainforestqa.com/auth/saml/callback`
* ACS (Consumer) URL: `https://app.rainforestqa.com/auth/saml/callback`
* SAMLSubject NameID: `email`
* SAMLSubject NameID Format: `urn:oasis:names:tc:SAML:1.0:nameid-format:unspecified`

<Image alt="910" border={false} src="https://files.readme.io/dbefd4b-L5Yuo2WU.png" title="L5Yuo2WU.png" />

No changes are needed to the Identity Management tab

5. On the User Groups tab, enter in the groups that should have access to Rainforest.
   6\. Click “Activate”

<Image alt="936" border={false} src="https://files.readme.io/172fd9e-e8VyKVnk.png" title="e8VyKVnk.png" />

7. Click “continue” to confirm the new SSO connector instance.

<Image alt="610" border={false} src="https://files.readme.io/71e736c-43C1-Ids.png" title="43C1-Ids.png" />

8. Click on RainforestQA SSO application.
9. Go to the SSO tab, click "Export Metadata", and send the file to the Rainforest team.

<Image alt="925" border={false} src="https://files.readme.io/c1713f9-ZGlqhUbI.png" title="ZGlqhUbI.png" />