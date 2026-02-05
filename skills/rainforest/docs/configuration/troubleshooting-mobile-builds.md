# Troubleshooting Mobile Builds

Learn how to troubleshoot errors with iOS and Android mobile app builds.

## VM Configuration Considerations

### iOS VMs

* The build should be a <code>.zip</code> file with the <code>.app</code> file included.
* The build should  be compiled for **x86**.
* The following line in the app logs indicates that an app was not build to run in the simulators:
  > Program specified by service does not contain one of the requested architectures.
* When creating the <code>.app</code> file, the user must include the <code>-sdk iphonesimulator</code> parameter in the Xcodebuild command.
* Test your <code>.app</code> locally by dragging and dropping the <code>.app</code> file onto your local Xcode simulator. If it does not work on your iOS simulator, it won’t work on ours.
* If you need help with Xcodebuild, check out Apple’s <a href="https://developer.apple.com/library/content/technotes/tn2339/_index.html" target="_blank">documentation</a>.

### Android VMs

* The build should  be a <code>.apk</code> or <code>.aab</code> file.
* The build should  be compiled to run on **x86**.

## The Run Fails with “Couldn’t download file…”

We recommend uploading the app via the <a href="/docs/the-rainforest-cli" target="_blank">CLI</a> or directly in-app if possible. For more information, see:

* <a href="/docs/how-to-configure-your-app-for-ios-vm-testing" target="_blank">How to Configure Your App for iOS VM Testing</a>
* <a href="/docs/how-to-configure-your-app-for-android-vm-testing" target="_blank">How to Configure Your App for Android VM Testing</a>

This error occurs when the application fails to download from the provided direct download link. To resolve this:

1. Ensure the test is pointing to an App Source and not a Site URL for *all* environments.
2. Try downloading the app using only the specified App URL without a redirect or button click. Remember to provide any required credentials.
3. Apps hosted on Dropbox should specify <code>dl=1</code> as a query parameter on the App URL. Doing so forces the app to download.

## The App URL Isn’t a Direct Download Link

The hosted file URL must be a <a href="https://en.wikipedia.org/wiki/Direct_download_link" target="_blank">direct download link</a>. If it isn’t, Rainforest can’t install the app.

* For Dropbox links, the App URL must end with <code>dl=1</code>. For more information, see this <a href="https://www.dropbox.com/en/help/201" target="_blank">Dropbox help article</a>.
* If you still experience problems, try <a href="https://techapple.net/2014/04/trick-obtain-direct-download-links-dropbox-files-dropbox-direct-link-maker-tool-cloudlinker/" target="_blank">this workaround</a> from TechApple.

## The Run Fails with “Please check that your app is configured properly.”

This error occurs when it’s not possible to install or launch the app on the VM because the build isn’t configured correctly.

* **iOS.** Make sure your app is set up as a <code>.app</code> file, not <code>.ipa</code>.
* **Android.** Make sure the android <code>.apk</code>or <code>.aab</code> is compiled for **x86**, not ARM.

## The Browser Displays, Not the App

If testers report that the browser shows instead of the app, the app crashed after launch. Search the app logs for the error event and watch the tester video.

## The App Doesn’t Install on Android Real Devices

An Android test using a real device cannot install if it doesn’t support the Android version that’s on the device. The following error message appears when the app requires a newer Android version:

> Requires newer sdk version X (current version is Y)

## Testing Your iOS Build

If your application doesn’t run correctly on Rainforest’s VMs, we recommend you test it *locally* to ensure your app is configured to run in a simulator. Try the following code:

```
# list devices
xcrun simctl list
Ex: iPhone 7 (BCFE928E-1FFB-446B-A41C-288558412F0D) (Shutdown)

# open the simulator
open -a /Applications/Xcode.app/Contents/Developer/Applications/Simulator.app/Contents/MacOS/Simulator --args -CurrentDeviceUDID BCFE928E-1FFB-446B-A41C-288558412F0D

# install .app`
# xcrun simctl install
xcrun simctl install BCFE928E-1FFB-446B-A41C-288558412F0D /tmp/Example.app

# get bundle ID
osascript -e ‘id of app “/tmp/Example.app”‘
# Ex: com.rainforestqa.ExampleApp

# launch app
#xcrun simctl launch
xcrun simctl launch BCFE928E-1FFB-446B-A41C-288558412F0D
com.rainforestqa.ExampleApp

# terminate app
xcrun simctl terminate BCFE928E-1FFB-446B-A41C-288558412F0D
com.rainforestqa.ExampleApp

# uninstall app
xcrun simctl uninstall BCFE928E-1FFB-446B-A41C-288558412F0D
com.rainforestqa.ExampleApp

# shutdown the simulator
xcrun simctl shutdown BCFE928E-1FFB-446B-A41C-288558412F0D
```

## Whitelist the Rainforest IP Addresses

Rainforest testers come from various IP addresses, and secure test environments often block testers from reaching your site. To avoid this problem, whitelist the IP addresses. For more information, see <a href="/docs/which-ip-addresses-do-rainforest-tests-come-from" target="_blank">Which IP Addresses Do Rainforest Tests Come From?</a>.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*