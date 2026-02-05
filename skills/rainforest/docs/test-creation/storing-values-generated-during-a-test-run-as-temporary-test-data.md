# Storing generated values as temporary test data

Learn how to store values generated during a test run as temporary test data (i.e. variables)

## Overview

Not all test data can be defined ahead of time. Some pieces of data are generated during a test run (e.g., an invoice number generated from an order that needs to be validated in a backend system).

Use a store action to save these values that are generated as part of your test run so that you can either validate that they appear later in the test flow or you can use them as input for later actions like fill or type.

## How it works

1. **Create a store action**

   1. Select the store action type
   2. Take a screenshot of the area of the page that contains the dynamic value

      <Image align="center" src="https://files.readme.io/2d5c2fcebd53662a5aae7da80e34930ab2a9b8fcc2e29fbeebadcfa467caf641-image.png" />

      iii. Set a mask over the dynamic value that you wish to store and reference later in your test. This is the value that will change each time the test is previewed or run.
   3. <Image align="center" className="border" width="500px" border={true} src="https://files.readme.io/38c628e781b0b4b28bc8517b8adc9f0abdc9690743dd8f5570105a4318108078-image_1.png" />

      iv. Optional: Rename your temporary test data.

      <Image alt="image.png" align="center" className="border" border={true} src="https://files.readme.io/1cf949ecacd7a71ef64aaec09be3aba7b969b8922070cfb3a7579863a21357d2-image_2.png" />
2. Reference the stored test data later in your test by using the same test data input that you’d use for non-temporary test data.

<Image alt="image.png" align="center" className="border" border={true} src="https://files.readme.io/6294e109674abf9289e4b3640df7323b2340ef6aa322cd260f9d493a44d6e73c-image_3.png" />

## FAQ

1. Can I preview tests temporary test data?
   1. Yes, just be sure to only preview steps that reference your temporary variable after you’ve previewed the step that stores a value.
2. Can I see which values have been stored already while writing or previewing my test?

   1. Yes, you can see any saved values in the header above the virtual machine

   <Image alt="image.png" align="center" className="border" border={true} src="https://files.readme.io/ed948347e7de75d1a24682f90db63813228e953e1230ec42bb62c489f769f4d2-image_4.png" />
3. Can I override the stored value?
   1. Yes. If you include multiple store actions in the same test with the same name for test data you created within an earlier stored action, your value will be overridden.