import io
import re
import sys
from urllib import error
from urllib.request import urlopen

# Author: Nikita "Nik"/"niksharpkings" Sharpio
# For: dataannotation.tech job application
# My Github - https://github.com/Niksharpkings/Decode-Google-Doc-Table-Grid-py/
# Define main function that takes a Google Doc URL and prints the decoded grid
def decode_google_doc(url: str) -> None:
    """
    Fetch a published Google Doc containing a table with:
        | x-coordinate | Character | y-coordinate |
    Reconstruct the grid and print the hidden message.
    """ # Docstring explaining the function purpose and expected table format
    # Open the URL and fetch the HTML content from the published Google Doc
    with urlopen(url) as response: # Open the URL and fetch the response
        html = response.read().decode("utf-8") # Decode the response bytes to UTF-8 string
    cells = re.findall(r"<td[^>]*>(.*?)</td>", html, re.DOTALL) # Extract all table cell data from HTML using regex pattern for <td> tags
    # Initialize list to store cleaned cell text without HTML tags
    cleaned = [] # List to store cleaned cell text without HTML tags
    # Iterate through each extracted cell
    for cell in cells: # Iterate through each extracted cell to clean HTML tags and whitespace
        text = re.sub(r"<.*?>", "", cell) # Remove all HTML tags from the cell content using regex
        # Replace HTML non-breaking space entities with regular spaces
        text = ( # Start processing the text by replacing HTML entities and stripping whitespace
            text.replace("&nbsp;", " ") # Replace HTML non-breaking space entities with regular spaces
            .replace("&#160;", " ") # Replace numeric HTML space entity with regular space
            .strip() # Strip leading and trailing whitespace
        )
        # Add cleaned text to the list
        cleaned.append(text) # Append cleaned text to the list of cleaned cells
    # Initialize list to store coordinate and character tuples
    points = [] # List to store valid (x, y, character) tuples extracted from the table
    # Iterate through cleaned cells in groups of 3 (x, char, y pattern)
    for i in range(0, len(cleaned) - 2, 3):  # Process cells in groups of three (x, char, y)
        x_str, char, y_str = cleaned[i:i+3]  # Extract x-coordinate, character, and y-coordinate from three consecutive cells
        # Try to convert and process the coordinate data
        try:
            x = int(x_str) # Convert x string to integer
            y = int(y_str) # Convert y string to integer

            if len(char) == 0: # If character is empty, replace with space
                char = " "     # Replace empty character with space

            # Add valid data point (x, y, character) to points list
            points.append((x, y, char)) # Append the valid (x, y, character) tuple to the points list
        except ValueError: # Catch conversion errors from header rows or invalid data
            # Skip rows that contain non-integer coordinates
            continue # Skip this row and move to the next one
    # Check if any valid coordinate data was found
    if not points: # If no valid points were found, raise an error
        # Raise error if no valid data points extracted
        raise ValueError("No valid coordinate data found.") # Raise ValueError when points list is empty
    # Find maximum x-coordinate to determine grid width
    max_x = max(x for x, _, _ in points) # Maximum x-coordinate among all points
    # Find maximum y-coordinate to determine grid height
    max_y = max(y for _, y, _ in points) # Maximum y-coordinate among all points
    # Create 2D grid filled with spaces: height = max_y + 1, width = max_x + 1
    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)] # Initialize grid with spaces
    # Place each character at its corresponding (x, y) position in the grid
    for x, y, char in points:
        # Set grid position to the character from the data
        grid[y][x] = char # Place character at its (x, y) position in the grid
    # Print grid from top to bottom (highest y value first for correct orientation)
    for y in range(max_y, -1, -1): # Iterate over rows from top to bottom
        # Convert row to string, join characters, and remove trailing spaces
        print("".join(grid[y]).rstrip()) # Print each row of the grid
# Check if script is run directly (not imported as a module)
if __name__ == "__main__": # Entry point when script is run directly
    # Check if running on Windows platform
    # Wrap stdout to use UTF-8 encoding instead of default Windows encoding
    if sys.platform == "win32": # If running on Windows
        # Set stdout to UTF-8 encoding
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8') # Set stdout to UTF-8 encoding
    # Check if exactly 2 arguments provided (script name + URL)
    if len(sys.argv) != 2: # If incorrect number of arguments provided
        # Prompt user to input URL since none was provided as command-line argument
        url = input("No URL provided. Enter the published Google Doc URL (or press Ctrl+C to exit): ").strip()
        # Check if user entered an empty string
        if not url: # If user entered an empty string
            print("No URL provided. Exiting.") # Print message and exit if no URL was entered
            sys.exit(0) # Exit with status code 0 for normal termination
    # If correct number of arguments, use the provided URL
    else:
        # Get the URL from command-line argument
        url = sys.argv[1] # Get the URL from command-line argument
    # Try to execute the decoding function
    try:
        # Attempt to decode the Google Doc using the provided URL
        decode_google_doc(url) # Call decode function with the URL
    # Catch any exception that occurs during execution
    except KeyboardInterrupt: # Handle user interrupt (Ctrl+C)
        # Handle user interrupt (Ctrl+C)
        print("\nInterrupted by user. Exiting.") # Print message for user interrupt
        sys.exit(0) # Exit with status code 0 for normal termination
    # Catch value errors (invalid data) and URL errors
    except (ValueError, error.URLError) as e: # Handle ValueError and URLError exceptions
        # Print error message
        print(f"Error: {e}") # Print the exception message
        # Exit with error code 1
        sys.exit(1) # Exit with status code 1 for errors