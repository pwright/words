# Skupper Description Generator

This tool allows you to write interactive definitions in simple Markdown and converts them into a generic format that can be embedded in web pages or documentation sites.

## How to use

1.  **Edit `source.md`**:
    * Write your content in normal Markdown.
    * To create a dropdown, use curly braces: `{option1|option2|option3}`.
    * To define the context for those options, use reference syntax at the bottom: `[option1]: Your definition here.`

2.  **Run the script**:
    * Open your terminal/command prompt in this folder.
    * Run: `python build.py`

3.  **View Output**:
    * The script creates a file called `output.md`.
    * This file contains your text with the interactive HTML widget embedded within it.
    * **Note:** You must view `output.md` in a browser or a documentation system (eg ` markdown-it ./output.md > docs/index.html`) that supports HTML. Standard GitHub/GitLab previews may block the interactivity for security reasons.

## Requirements
* Python 3 installed on your machine.