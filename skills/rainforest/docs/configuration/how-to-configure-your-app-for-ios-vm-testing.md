# How to Configure Your App for iOS VM Testing

Learn the different ways to make your iOS app available for testing.

## Setting Up iOS Builds

To run tests on an iOS VM, follow these steps to set up your app as a <code>.app</code> file. Make sure to install the <a href="https://developer.apple.com/library/content/technotes/tn2339/_index.html" target="_blank">Xcode command line tools</a>.

Generate a simulator build using the <code>xcodebuild</code> command. To create simulator builds, you must build your app for **x86 64-bit**. The command you run to create the build should look similar to this:

```text
xcodebuild ENABLE_BITCODE=NO -workspace
'/path/to/YourWorkspace.xcworkspace' -scheme 'myScheme' -arch x86_64
-sdk iphonesimulator
```

<Table align={["left","left"]}>
  <thead>
    <tr>
      <th>
        Parameter
      </th>

      <th>
        Description
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        ENABLE\_BITCODE=NO
      </td>

      <td>
        Turns off bitcode for the build.
      </td>
    </tr>

    <tr>
      <td>
        -workspace
      </td>

      <td>
        Takes your <code>.xcworkspace</code> file.
      </td>
    </tr>

    <tr>
      <td>
        -scheme
      </td>

      <td>
        This is the build scheme.
        Note that you can also use <code>-project myproject.xcodeproj</code> or <code>-target myTarget</code>, depending on your setup.
      </td>
    </tr>

    <tr>
      <td>
        -arch x86\_64
      </td>

      <td>
        Sets the build to 64-bit, which allows it to run on simulators.
        If you need to build a 32-bit version, use <code>-arch i386</code>. Apple deprecated 32-bit support in iOS 11, so most builds should be 64-bit. Note that your app must be built with one of these to run on simulators.
      </td>
    </tr>

    <tr>
      <td>
        -sdk iphonesimulator
      </td>

      <td>
        Sets the sdk to *simulator*.
        If you want a specific SDK, you can list your installed SDKs using the command <code>xcodebuild -showsdks</code> and changing the option to be explicit: <code>-sdk iphonesimulator11.1</code>.
      </td>
    </tr>
  </tbody>
</Table>

Depending on your setup, you may need to use the option <code>-configuration 'Debug'</code> or <code>-configuration 'Release'</code>. For more information on <code>xcodebuild</code>, see Apple’s <a href="https://developer.apple.com/library/content/technotes/tn2339/_index.html" target="_blank">developer documentation</a>.

> 🚧 Important
>
> * Test your app on a local iOS simulator by dragging and dropping the file onto your local Xcode simulator. If it doesn’t work in your local simulator, it won’t work in ours.
> * Zip the <code>.app</code> file. Rainforest supports <code>.zip</code>, <code>.tar</code> and <code>.gz</code>.
> * Make sure the file is **not** <code>.ipa</code>, which would only work on real devices, whereas <code>.app</code> can be used on simulators.
> * Use <a href="https://developer.apple.com/documentation/apple-silicon/building-a-universal-macos-binary#Determine-Whether-Your-Binary-Is-Universal">lipo tool</a> to confirm that your binary supports x86\_64 architecture

## Uploading Your Application to Rainforest

After setting up your application for testing, there are 3 options for uploading the app to Rainforest:

* Uploading in-app
* Uploading via the CLI
* Uploading via a direct download link

If your app doesn’t load properly, check out <Anchor label="Troubleshooting Mobile Builds" target="_blank" href="troubleshooting-mobile-builds">Troubleshooting Mobile Builds</Anchor>.

### Uploading Your Mobile App In-App

Rainforest allows mobile app uploads in your <a href="https://app.rainforestqa.com/settings/sites" target="_blank">Sites and Environments</a> settings.

1. Click the Settings icon (gear) in the navigation bar, then click Sites & environments.
2. Select the *Apps* tab, then click the **Add new app** button
3. Give the app a unique name.
4. Select the appropriate app type and add any URL or a direct download URL. Then, click Done.
5. Click the app you added. Then, click the Upload button.

<Image align="center" alt={1368} border={false} caption="Uploading your mobile app using the UI." title="Screen Recording 2021-05-21 at 03.08 PM.gif" src="https://files.readme.io/70fad250253af20808470ba86937625615dcb0b924e0893865c64981dfd7b43e-Screenshot_2025-07-08_at_12.14.39_PM.png" />

### Uploading Your Mobile App via the CLI

To upload your mobile app via the CLI, install the Rainforest command-line interface. For more information, see <a href="/docs/how-to-install-the-cli" target="_blank">How to Install the CLI</a>.

1. After setup, use the following CLI command to view your list of environments:\ <code>rainforest environments --token YOUR\_TOKEN </code>
2. Use this command to view your list of sites:\ <code>rainforest sites --token YOUR\_TOKEN</code>
3. Look up the relevant site ID and environment ID using the <a href="https://app.rainforestqa.com/settings/sites" target="_blank">Sites and Environments</a> page in Rainforest.
4. Use this command to upload your app.\ <code>rainforest mobile-upload --token YOUR\_TOKEN --site-id 1234 --environment-id 5678 my\_app.apk</code>
   **Note:** Rainforest stores your app in a secure, nonpublic location.
5. Return to the **Settings** page to view your newly uploaded app.

<Image align="center" alt={929} border={false} caption="Rainforest stores your app in a secure location." title="Screen Shot 2021-05-21 at 3.09.56 PM.png" src="https://files.readme.io/17716a9-Screen_Shot_2021-05-21_at_3.09.56_PM.png" />

### Setting Up Your iOS Application File as a Direct Download Link

Use a direct download link as an alternative to uploading your app via the CLI or in-app.

1. Generate a simulator build using the <code>xcodebuild</code> command. See [Setting Up iOS Builds](#setting-up-ios-builds).
2. Host your app somewhere that supports direct downloads. The hosted file URL must be a <a href="https://en.wikipedia.org/wiki/direct_download_link" target="_blank">direct download link</a>.
3. Click the Settings icon (gear) in the navigation bar, then click Sites & environments.
4. Select the *Apps* tab, then click the **Add new app** button
5. Give the app a unique name.
6. Select the appropriate app type and add a direct download URL. Then, click Done.

Rainforest automatically downloads and installs your Android application on our VMs from this URL when you run a mobile test.

<br />

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*