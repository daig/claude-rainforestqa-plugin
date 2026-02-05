# Testing Desktop Application Installation

Learn how to write instructions for downloading and installing applications.

Rainforest supports [desktop application testing](https://www.rainforestqa.com/blog/desktop-application-testing). This article describes the options for writing the instructions.

## Add a Download Action

Add a download action and upload the file directly to the test steps to use it within the virtual machine. Learn more [here](download-files-to-the-rainforest-vm).

1. Add a download action

   <Image align="center" alt="image.png" border={false} caption="Download action" src="https://files.readme.io/1058e320d0292d8b48084f8cc8174f377ecb0de6a6a8ce9d7d22e16649b254ca-image_5.png" />

   <br />
2. Search for a file in your file explorer or drag and drop a file into the action.

<Image align="center" alt="image.png" border={false} src="https://files.readme.io/c28970593b7596c16444d54fb172bec7d9a8743ba137011b1b13a309a7cf3905-image_6.png" />

3. Select the expected behavior for your download action. You can set the action to:
   1. Open the downloaded action
   2. Open the finder window of the downloads folder so you can select the downloaded file.
   3. Download the file and do nothing else (i.e. download it in the background)
4. Either preview your download action or run the test to execute the download action.

## Create steps to Download the Desktop Application

1. Navigate to [https://example.com/download](https://example.com/download).
2. Click the Download button.
3. Add a wait action to allow time for the app to download.
4. Click the downloaded file.
5. Use Click actions to complete the installation instructions.
6. Click on the Example app to open.

## Create steps with a Direct Download Link to an Application File

Create a <a href="https://en.wikipedia.org/wiki/Direct_download_link" target="_blank">direct download link</a> to the desktop application file.

1. Navigate to [https://www.dropbox.com/s/a1b2c3d4ef5gh6/example.docx?dl=1](https://www.dropbox.com/s/a1b2c3d4ef5gh6/example.docx?dl=1)
2. Add a wait action to allow time for the app to download.
3. Click the downloaded file.
4. Use Click actions to complete the installation instructions.
5. Click on the Example app to open.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*