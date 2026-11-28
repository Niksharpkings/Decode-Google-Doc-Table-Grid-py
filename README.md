# Decode-Google-Doc-Table-Grid-py

### Author: Nikita "Nik"/"niksharpkings" Sharpio
### For: dataannotation.tech job application
### My Github - https://github.com/Niksharpkings/Decode-Google-Doc-Table-Grid-py/
### Define main function that takes a Google Doc URL and prints the decoded grid

## GitHub Pages
https://www.github.com/niksharpkings/Decode-Google-Doc-Table-Grid-py

## Problem:
> It decodes a published Google Doc containing a table of Unicode characters with x/y coordinates, then reconstructs and displays a hidden message as ASCII art.
> This project is part of a dataannotation.tech job application.
> You are given a published Google Doc like this one below that contains a list of Unicode characters and their positions in a 2D grid.

## Task:
> Write a function that takes in the URL for such a Google Doc as an argument, retrieves and parses the data in the document, and prints the grid of characters.
> When printed in a fixed-width font, the characters in the grid will form a graphic showing a sequence of uppercase letters, which is the secret message.
> The document specifies the Unicode characters in the grid, along with the x- and y-coordinates of each character.
> The minimum possible value of these coordinates is 0. There is no maximum possible value, so the grid can be arbitrarily large.
> Any positions in the grid that do not have a specified character should be filled with a space character.
> You can assume the document will always have the same format as the example document linked above.

## Note:
> The coordinates (0, 0) will always correspond to the same corner of the grid as in this example, so make sure to understand in which directions the x- and y-coordinates increase.

## Specifications:
> • Code must be in Python • You may write helper functions, but there should be one function that:
> • Takes in one argument, which is a string containing the URL for the Google Doc with the input data, AND
> • When called, prints the grid of characters specified by the input data, displaying a graphic of correctly oriented uppercase letters.
> • The decoder fetches the document, parses the table, builds a 2D grid, and displays the characters in proper orientation to reveal a hidden message.

## Usage
### Command Line:
> • Open the project with VS Code Live Server, or start the interactive web interface • From the project directory: • Decodes the document and prints the grid.

```Terminal
python decode_grid.py <published-google-doc-url>
```

### Example Published Google Doc URL:
https://docs.google.com/document/d/e/.../pub

## How It Works
> Validate and fetch the document – Accepts only a published Google Docs URL, retrieves the document's public HTML, and verifies that the response contains usable table data.
> Locate and parse the input table – Finds the table that matches the expected format, then reads each data row and extracts three values: the x-coordinate, the Unicode character, and the y-coordinate.
> Validate each grid entry – Converts coordinates to non-negative integers, verifies that they fit within the supported integer range, and confirms that the character is a valid single Unicode code point.
> Build the coordinate grid – Stores each character at (x, y) in an in-memory 2D map, tracks the smallest and largest coordinates, and fills every unspecified position inside the resulting bounds with a space character.
> Determine the correct orientation – Treats x as the horizontal axis (increasing from left to right) and y as the vertical axis (increasing from bottom to top).
> Render and print the graphic – Iterates through rows from the highest y-coordinate down to zero and then prints each row from the lowest x-coordinate to the highest, preserving blank columns and lines so the fixed-width output reveals the hidden uppercase message.

## Example #1:
> Document showing the format of the input data for the coding assessment exercise:

### Example
#### Input Table (Google Doc):
SHARPIO - https://docs.google.com/document/d/e/2PACX-1vQnHIbUsARBhaNpFCvCelfmMZWLZ7-7rdc8Pz9eipVTimPaapoM5mc7myCX6O5tBy8qHZaHPBf3vJiX/pub

#### Terminal:
```Terminal
python decode_grid.py https://docs.google.com/document/d/e/2PACX-1vQnHIbUsARBhaNpFCvCelfmMZWLZ7-7rdc8Pz9eipVTimPaapoM5mc7myCX6O5tBy8qHZaHPBf3vJiX/pub
```
```
| x-coordinate | Character | y-coordinate |
| ------------ | --------- | ------------ |
| 0            | ▄         | 2            |
| 1            | ▀         | 2            |
| 2            | ▀         | 2            |
| 3            | ▄         | 2            |
| 5            | █         | 2            |
| 8            | █         | 2            |
| 10           | ▄         | 2            |
| 11           | ▀         | 2            |
| 12           | ▀         | 2            |
| 13           | ▄         | 2            |
| 15           | █         | 2            |
| 16           | ▀         | 2            |
| 17           | ▀         | 2            |
| 18           | ▄         | 2            |
| 20           | █         | 2            |
| 21           | ▀         | 2            |
| 22           | ▀         | 2            |
| 23           | ▄         | 2            |
| 25           | ▀         | 2            |
| 26           | █         | 2            |
| 27           | ▀         | 2            |
| 29           | ▄         | 2            |
| 30           | ▀         | 2            |
| 31           | ▀         | 2            |
| 32           | ▄         | 2            |
| 1            | ▀         | 1            |
| 2            | ▀         | 1            |
| 3            | ▄         | 1            |
| 5            | █         | 1            |
| 6            | ▀         | 1            |
| 7            | ▀         | 1            |
| 8            | █         | 1            |
| 10           | █         | 1            |
| 11           | ▀         | 1            |
| 12           | ▀         | 1            |
| 13           | █         | 1            |
| 15           | █         | 1            |
| 16           | ▀         | 1            |
| 17           | ▀         | 1            |
| 18           | █         | 1            |
| 20           | █         | 1            |
| 21           | ▀         | 1            |
| 22           | ▀         | 1            |
| 23           | █         | 1            |
| 26           | █         | 1            |
| 29           | █         | 1            |
| 33           | █         | 1            |
| 0            | ▀         | 0            |
| 1            | ▄         | 0            |
| 2            | ▄         | 0            |
| 3            | ▀         | 0            |
| 5            | █         | 0            |
| 8            | █         | 0            |
| 10           | █         | 0            |
| 13           | █         | 0            |
| 15           | █         | 0            |
| 17           | ▀         | 0            |
| 18           | █         | 0            |
| 20           | █         | 0            |
| 25           | ▄         | 0            |
| 26           | █         | 0            |
| 27           | ▄         | 0            |
| 29           | ▀         | 0            |
| 30           | ▄         | 0            |
| 31           | ▄         | 0            |
| 32           | ▀         | 0            |
```
#### Output Grid:
```
▄▀▀▄ █  █ ▄▀▀▄ █▀▀▄ █▀▀▄ ▀█▀ ▄▀▀▄
 ▀▀▄ █▀▀█ █▀▀█ █▀▀█ █▀▀█  █  █   █
▀▄▄▀ █  █ █  █ █ ▀█ █    ▄█▄ ▀▄▄▀
```
> • The simplified example document linked above draws out the letters 'SHARPIO':

## Example #2:
### Input Grid:
F - (dataannotation.tech Google-Doc) - https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub

### Terminal:
python decode_grid.py https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub
```
| x-coordinate   | Character   | y-coordinate  |
| -------------- | ----------- | ------------- |
| 0              | █           | 0             |
| 0              | █           | 1             |
| 0              | █           | 2             |
| 1              | ▀           | 1             |
| 1              | ▀           | 2             |
| 2              | ▀           | 2             |
| 2              | ▀           | 3             |
| -------------- | ----------- | ------------- |
```
### Output Grid:
```
█▀▀▀
█▀▀ 
█   
```
> • The simplified example document linked above draws out the letter 'F':

## Features
> ✅ Language: Python
> ✅ No external dependencies – pure Python
> ✅ Dependencies: None
> ✅ Handles Unicode characters entities correctly
> ✅ Full input validation – coordinates, table structure, and URL format
> ✅ Secure URL validation – only accepts published Google Docs URLs
> ✅ Interactive web interface – visual feedback, error messages, source code display
> ✅ Command-line support – easy to integrate into scripts
## Technical Details
### Validation Rules
#### The decoder validates:

> Published Google Docs URLs (https://docs.google.com/document/d/e/.../pub)
> Table structure (exactly 3 columns with correct headers: x-coordinate, character, y-coordinate)
> Coordinates are non-negative integers within safe integer range
> Characters are single Unicode code points