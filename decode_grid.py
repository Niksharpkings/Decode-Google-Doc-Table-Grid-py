import re
import urllib.request

# Import regular expressions module for pattern matching and HTML parsing
# Import urllib module to fetch content from URLs

# Define main function that takes a Google Doc URL and prints the decoded grid
def decode_google_doc(url: str) -> None:
    """
    Fetch a published Google Doc containing a table with:
        | x-coordinate | Character | y-coordinate |
    Reconstruct the grid and print the hidden message.
    """

    # Open the URL and fetch the HTML content from the published Google Doc
    with urllib.request.urlopen(url) as response:
        # Decode the response bytes to UTF-8 string
        html = response.read().decode("utf-8")

    # Extract all table cell data from HTML using regex pattern for <td> tags
    cells = re.findall(r"<td[^>]*>(.*?)</td>", html, re.DOTALL)

    # Initialize list to store cleaned cell text without HTML tags
    cleaned = []
    # Iterate through each extracted cell
    for cell in cells:
        # Remove all HTML tags from the cell content using regex
        text = re.sub(r"<.*?>", "", cell)
        # Replace HTML non-breaking space entities with regular spaces
        text = (
            text.replace("&nbsp;", " ")
            # Replace numeric HTML space entity with regular space
            .replace("&#160;", " ")
            # Strip leading and trailing whitespace
            .strip()
        )
        # Add cleaned text to the list
        cleaned.append(text)

    # Initialize list to store coordinate and character tuples
    points = []

    # Iterate through cleaned cells in groups of 3 (x, char, y pattern)
    for i in range(0, len(cleaned) - 2, 3):
        # Extract x-coordinate, character, and y-coordinate from three consecutive cells
        x_str, char, y_str = cleaned[i:i+3]

        # Try to convert and process the coordinate data
        try:
            # Convert x string to integer
            x = int(x_str)
            # Convert y string to integer
            y = int(y_str)

            # If character is empty, replace with space
            if len(char) == 0:
                char = " "

            # Add valid data point (x, y, character) to points list
            points.append((x, y, char))
        # Catch conversion errors from header rows or invalid data
        except ValueError:
            # Skip rows that contain non-integer coordinates
            continue

    # Check if any valid coordinate data was found
    if not points:
        # Raise error if no valid data points extracted
        raise ValueError("No valid coordinate data found.")

    # Find maximum x-coordinate to determine grid width
    max_x = max(x for x, _, _ in points)
    # Find maximum y-coordinate to determine grid height
    max_y = max(y for _, y, _ in points)

    # Create 2D grid filled with spaces: height = max_y + 1, width = max_x + 1
    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    # Place each character at its corresponding (x, y) position in the grid
    for x, y, char in points:
        # Set grid position to the character from the data
        grid[y][x] = char

    # Print grid from top to bottom (highest y value first for correct orientation)
    for y in range(max_y, -1, -1):
        # Convert row to string, join characters, and remove trailing spaces
        print("".join(grid[y]).rstrip())


# Check if script is run directly (not imported as a module)
if __name__ == "__main__":
    import io
    import sys
    
    # Check if running on Windows platform
    # Wrap stdout to use UTF-8 encoding instead of default Windows encoding
    if sys.platform == "win32":
        # Import io module for stream handling
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

    # Check if exactly 2 arguments provided (script name + URL)
    if len(sys.argv) != 2:
        # Prompt user to input URL since none was provided as command-line argument
        url = input("No URL provided. Enter the published Google Doc URL (or press Ctrl+C to exit): ").strip()
        # Check if user entered an empty string
        if not url:
            # Print message and exit if no URL was entered
            print("No URL provided. Exiting.")
            sys.exit(0)
    # If correct number of arguments, use the provided URL
    else:
        # Get the URL from command-line argument
        url = sys.argv[1]
    
    # Try to execute the decoding function
    try:
        # Call decode function with the URL
        decode_google_doc(url)
    # Catch any exception that occurs during execution
    except KeyboardInterrupt:
        # Handle user interrupt (Ctrl+C)
        print("\nInterrupted by user. Exiting.")
        sys.exit(0)
    # Catch any other exception that occurs during execution
    except Exception as e:
        # Print error message
        print(f"Error: {e}")
        # Exit with error code 1
        sys.exit(1)
            
