# Download files to the Rainforest VM

# Overview

Tests sometimes require interacting with files like executables, PDFs, CSVs, etc. Use the download action to access these files in your tests. First, save these files to your Rainforest test by using a download action. Then when the test is either previewed or run, Rainforest automation will upload them to the virtual machine.

# How It Works

1. Add a download action

   <Image alt="image.png" align="center" src="https://files.readme.io/1058e320d0292d8b48084f8cc8174f377ecb0de6a6a8ce9d7d22e16649b254ca-image_5.png">
     Download action
   </Image>

   <br />
2. Search for a file in your file explorer or drag and drop a file into the action.

<Image alt="image.png" align="center" src="https://files.readme.io/c28970593b7596c16444d54fb172bec7d9a8743ba137011b1b13a309a7cf3905-image_6.png" />

3. Select the expected behavior for your download action. You can set the action to:
   1. Open the downloaded action
   2. Open the finder window of the downloads folder so you can select the downloaded file.
   3. Download the file and do nothing else (i.e. download it in the background)
4. Either preview your download action or run the test to execute the download action.

<Image alt="image.png" align="center" src="https://files.readme.io/d0c5c23299290385e50d03961036411a46a359a49715b9d930b86e0d9af9a9ee-image_7.png" />

**FAQs:**

1. Is there a limit to the file size that I can add to a download action?
   1. Yes, the limit is 1GB.
2. Can I access files that I’ve previously uploaded to other Rainforest steps or tests?
   1. Not directly no; there is no file management in Rainforest. Each file is only accessible within the individual step where it was added. That said, to make these files reusable, you can extract your download action into a [reusable snippet](https://help.rainforestqa.com/docs/reusable-snippets).