# Supported Web Browsers and Mobile Device Specs

Learn which platforms and devices our virtual machines support.

## Desktop Virtual Machines

Rainforest desktop web platforms are virtual machines (VMs) on which web regression tests can be run.

### Apple Safari Browsers

* Apple Safari Technology Preview on macOS 14 Sonoma
* Apple Safari 17 on macOS 13 Ventura
* Apple Safari 16 on macOS 12 Monterey
* Apple Safari 15 on macOS 12 Monterey

### Brave Browsers

* Brave on MS Windows 11

### Google Chrome Browsers

* Google Chrome on macOS 13 Ventura
* Google Chrome on MS Windows 11
* Google Chrome on MS Windows 10
* Google Chrome Beta on MS Windows 10

### Microsoft Edge Browsers

* Microsoft Edge on MS Windows 11
* Microsoft Edge on MS Windows 10
* Microsoft Edge based on Chromium on MS Windows 10
* Microsoft Edge Beta on MS Windows 10

### Mozilla Firefox Browsers

* Mozilla Firefox on macOS 10.14 Mojave
* Mozilla Firefox on MS Windows 11
* Mozilla Firefox on MS Windows 10
* Mozilla Firefox on MS Windows 7 Ultimate N

### Legacy Microsoft Internet Explorer Browser

* Internet Explorer 11 on MS Windows 7 Ultimate N
* Internet Explorer 10 on MS Windows 7 Ultimate N

## Mobile Virtual Machines

Rainforest mobile VMs can be used for both mobile web regression tests and Native Mobile Applications.

* iOS simulators are based on x86 architecture.
* Android emulators are based on x86 architecture for Android 11 and lower.
* Android emulators are based on X86\_64 architecture for Android 12 and higher.
* Simulators run iOS via Xcode on a virtual machine running macOS.
* Android emulators are from Google and run on Linux VMs running ubuntu.

### Android Phone Simulators

* Android 13
* Android 12
* Android 11

### Android Tablet Simulators

* Android 13
* Android 12

### Apple iPhone Simulators

* iPhone 12 iOS 17
* iPhone 12 iOS 16
* iPhone 12 iOS 15
* iPhone 11 Pro Max iOS 14

### Apple iPad Simulators

* iPad Air iOS 17
* iPad Air iOS 15
* iPad Air iOS 14

## Android and iOS Mobile Virtual Machines

Rainforest Android and iOS virtual machines mimic physical devices. They are spun up by Rainforest whenever they are requested for a test.

* Rainforest Android virtual machines utilize <a href="https://developer.android.com/studio/run/emulator" target="_blank">Android Emulators</a>, which simulate Android devices on desktop.
* Rainforest iOS virtual machines are <a href="https://help.apple.com/simulator/mac/" target="_blank">iPhone simulators</a> built on Xcode.

Learn more about configuration requirements in [this article](configuring-mobile-apps-for-testing)

## Apple macOS and iOS VM limitations

Starting from Monterey macOS Apple began moving features into native hardware implementation ([metal](https://developer.apple.com/metal/)).

Metal combines functions similar to OpenGL and OpenCL in one API. It is intended to improve performance by offering low-level access to the GPU hardware for apps on iOS, iPadOS, macOS, and tvOS.

We run our VMs in emulated environment and have no access to low level hardware drivers, hence any feature that uses it will not work.

The side effects of it could be different, like slow screen refresh or absence of picture until you force refresh emulator or browser window.

**List of features that are known to cause potential issues:**

* Maps
* OpenGL rendering in browser or iOS emulator
* Copy / Paste from outside of VM sometimes only works once

<hr />

*If you have any questions, reach out to us at  [support@rainforestqa.com](mailto:support@rainforestqa.com).*