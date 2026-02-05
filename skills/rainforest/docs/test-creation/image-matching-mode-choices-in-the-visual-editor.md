# Image Matching Mode Choices in the Visual Editor

Learn about our image matching choices in the visual editor.

## Overview

For each screenshot in a test, you can choose how Rainforest attempts to match the screenshot with elements appearing on the screen during a test. You have a choice between two matching modes:

1. Intelligent (the default)
2. Strict

<details>
  <summary>Image and Style Block</summary>

  <img className="mobile-image" src="https://files.readme.io/b656d8b-image_1.png" />

  <img className="mobile-image" src="https://files.readme.io/3f1bf95-Untitled_3.png" />

  <style>
    {`
          .img {
            display: inline-block;
          }
          img.mobile-image {
            width: 49%;
            display: inline-block;
          }
        `}
  </style>
</details>

## How Rainforest QA Image Matching Works

**Intelligent matching mode** is designed to evaluate elements on the screen like a human would. This means it’ll successfully match screenshots and elements while ignoring visual differences that most people wouldn’t notice, including:

* minor differences in color, font size, spacing, or rendering,
* appearance of text and mouse cursors over elements, and
* unimportant differences in white space (i.e., padding and margins).

**Strict mode** will *only* pass exact matches between screenshots and elements. Any failure to find an exact match between a screenshot and an element on the screen will result in a **FAIL**.

## How it Works

Our Intelligent matching mode will tolerate the kinds of changes, that a person would find difficult to notice. Those small differences will result in a **PASS**, just as you’d expect if a human were to see it.

| Reason                                             | IF you’ve captured this element                                     | AND your website or app shows this element                          | THEN the result would be |
| :------------------------------------------------- | :------------------------------------------------------------------ | :------------------------------------------------------------------ | :----------------------- |
| Text decoration                                    | <img src="https://files.readme.io/dcb96f5-email1.png" />           | <img src="https://files.readme.io/79b83fd-email3.png" />           | **PASS**                 |
| Font size                                          | <img src="https://files.readme.io/654ac9d-fontsize1.png" />        | <img src="https://files.readme.io/35c01bd-fontsize2.png" />        | **PASS**                 |
| Font weight                                        | <img src="https://files.readme.io/778fa89-fontweight1.png" />      | <img src="https://files.readme.io/7f22609-fontweight2.png" />      | **PASS**                 |
| Image size                                         | <img src="https://files.readme.io/e09f84c-imagesize1.png" />       | <img src="https://files.readme.io/b0a1eac-imagesize2.png" />       | **PASS**                 |
| Spacing between elements                           | <img src="https://files.readme.io/b28fde9-imagespacing1.png" />    | <img src="https://files.readme.io/059ed7f-imagespacing2.png" />    | **PASS**                 |
| Text color                                         | <img src="https://files.readme.io/d3938ec-textcolor1.png" />       | <img src="https://files.readme.io/b2a6634-textcolor2.png" />       | **PASS**                 |
| Background color                                   | <img src="https://files.readme.io/f28764a-backgroundcolor1.png" /> | <img src="https://files.readme.io/45da2cc-backgroundcolor2.png" /> | **PASS**                 |
| Mouse cursor shows up by accident                  | <img src="https://files.readme.io/5822750-cursor1.png" />          | <img src="https://files.readme.io/c4f997a-cursor2.png" />          | **PASS**                 |
| Text cursor that shows up by accident              | <img src="https://files.readme.io/fa83960-textcursor1.png" />      | <img src="https://files.readme.io/42f6415-textcursor2.png" />      | **PASS**                 |
| Text that renders differently in Windows and macOS | <img src="https://files.readme.io/602202a-browsers1.png" />        | <img src="https://files.readme.io/95eab03-browsers2.png" />        | **PASS**                 |

> 📘 Pro Tip
>
> Even though Intelligent matching mode is tolerant to differences, we still recommend you regularly update your element screenshots so they’re always up-to-date with the latest state of your website or app, increasing test stability.

And here are examples that we’d still consider **FAIL**:

|             |                                                         |                                                         |          |
| :---------- | :------------------------------------------------------ | :------------------------------------------------------ | :------- |
| Case Change | <img src="https://files.readme.io/d5e72af-cap1.png" /> | <img src="https://files.readme.io/45b7963-cap2.png" /> | **FAIL** |

Our Strict mode will not tolerate any differences between a screenshot and visual elements the virtual machine finds. We recommend you use this mode when you want to verify that an element appears *exactly* as it appears in its screenshot.

<hr />

*If you have any questions, reach out to us at [support@rainforestqa.com](mailto:support@rainforestqa.com).*