# Troubleshooting

Learn how to troubleshoot mobile app builds and tests.

<HTMLBlock>
  {`
  <style>
  .cm-s-neo {
    white-space: break-spaces;
    word-break: break-word;
  }
  </style>
  `}
</HTMLBlock>

> 👍 Is Your Mobile App Ready to Run in the Rainforest VMs?
>
> **Android**
> Make sure the Android <code>.apk</code> is compiled for x86, not ARM.
>
> **iOS**
> Make sure your app is set up as a <code>.app</code> file, not <code>.ipa</code>.
>
> **Note:** If you’re not sure your app has been compiled for testing, try launching it in Preview mode.

## Make Sure the App URL Is a Direct Download Link

The hosted file URL must be a <a href="https://en.wikipedia.org/wiki/Direct_download_link" target="_blank">direct download link</a>. If it isn’t, Rainforest can’t install the app.

* For Dropbox links, the App URL must end with <code>dl=1</code>. For more information, see this <a href="https://www.dropbox.com/en/help/201" target="_blank">Dropbox help article</a>.
* If you still experience problems, try <a href="https://techapple.net/2014/04/trick-obtain-direct-download-links-dropbox-files-dropbox-direct-link-maker-tool-cloudlinker/" target="_blank">this workaround</a> from TechApple.

## Whitelist the Rainforest IP Addresses

Rainforest testers come from various IP addresses. Secure environments often block them from reaching your application. [Whitelisting Rainforest IP addresses](which-ip-addresses-do-rainforest-tests-come-from) may be required.

## iOS Mobile App Builds

Try the following code to test whether your iOS build loads as expected in our simulator.

```text
# list devices
xcrun simctl list
Ex: iPhone 7 (BCFE928E-1FFB-446B-A41C-288558412F0D) (Shutdown)

# open the simulator
open -a /Applications/Xcode.app/Contents/Developer/Applications/Simulator.app/Contents/MacOS/Simulator --args -CurrentDeviceUDID BCFE928E-1FFB-446B-A41C-288558412F0D

# install .app`
# xcrun simctl install
xcrun simctl install BCFE928E-1FFB-446B-A41C-288558412F0D /tmp/Example.app

# get bundle ID
osascript -e 'id of app "/tmp/Example.app"'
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

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*