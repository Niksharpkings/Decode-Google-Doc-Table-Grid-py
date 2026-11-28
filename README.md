# Decode-Google-Doc-Table-Grid-py

### GitHub Pages

<code>https://www.github.com/niksharpkings/Decode-Google-Doc-Table-Grid-py</code>

## Problem:

> • It decodes a published Google Doc containing a table of Unicode characters with x/y coordinates, then reconstructs and displays a hidden message as ASCII art.
> • This project is part of a dataannotation.tech job application.
> • You are given a published Google Doc like this one below that contains a list of Unicode characters and their positions in a 2D grid.

## Task:

> • Write a function that takes in the URL for such a Google Doc as an argument, retrieves and parses the data in the document, and prints the grid of characters.
> • When printed in a fixed-width font, the characters in the grid will form a graphic showing a sequence of uppercase letters, which is the secret message.
> • The document specifies the Unicode characters in the grid, along with the x- and y-coordinates of each character.
> • The minimum possible value of these coordinates is 0. There is no maximum possible value, so the grid can be arbitrarily large.
> • Any positions in the grid that do not have a specified character should be filled with a space character.
> • You can assume the document will always have the same format as the example document linked above.

## Example:

> Document showing the format of the input data for the coding assessment exercise:

### Example URL:
```
https://docs.google.com/document/d/e/.../pub
```

## Note:
> The coordinates (0, 0) will always correspond to the same corner of the grid as in this example, so make sure to understand in which directions the x- and y-coordinates increase.

## Specifications:

> • Code must be in Python
> • You may write helper functions, but there should be one function that:
> • Takes in one argument, which is a string containing the URL for the Google Doc with the input data, AND
> • When called, prints the grid of characters specified by the input data, displaying a graphic of correctly oriented uppercase letters.
> • The decoder fetches the document, parses the table, builds a 2D grid, and displays the characters in proper orientation to reveal a hidden message.

## Usage
### Command Line:

> • Open the project with VS Code Live Server, or start the interactive web interface
> • From the project directory:
> • Decodes the document and prints the grid.

```
python decode_grid.py <published-google-doc-url>
```
## How It Works

1. **Fetch the document** – Reads the published as Google Doc terminal/console code
2. **Parse the table** – Extracts x-coordinate, character, and y-coordinate from each row
3. **Build the grid** – Creates a 2D map, filling unspecified positions with spaces
4. **Print top to bottom** – x increases to the right; y increases upward, so the largest y is printed first

## Example

Input Table (Google Doc):

```Google-Doc
https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub

| x-coordinate | Character | y-coordinate |
|--------------|-----------|-------------|
| 0            | █         | 0           |
| 0            | █         | 1           |
| 0            | █         | 2           |
| 1            | ▀         | 1           |
| 1            | ▀         | 2           |
| 2            | ▀         | 2           |
| 2            | ▀         | 3           |
|--------------|-----------|-------------|
```

Output Grid:

```
█▀▀▀
█▀▀ 
█   
```
> • The simplified example document linked above draws out the letter 'F':

## Features
- ✅ **Language:** Python
- ✅ **No external dependencies** – pure Python
- ✅ **Dependencies:** None
- ✅ **Handles Unicode characters** entities correctly
- ✅ **Full input validation** – coordinates, table structure, and URL format
- ✅ **Secure URL validation** – only accepts published Google Docs URLs
- ✅ **Interactive web interface** – visual feedback, error messages, source code display
- ✅ **Command-line support** – easy to integrate into scripts

## Technical Details
### Validation Rules

The decoder validates:

- Published Google Docs URLs (`https://docs.google.com/document/d/e/.../pub`)
- Table structure (exactly 3 columns with correct headers: x-coordinate, character, y-coordinate)
- Coordinates are non-negative integers within safe integer range
- Characters are single Unicode code points
