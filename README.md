# ALU Regex Data Extraction Project

## What This Project Does
This is my regex data extraction tool that I built for extracting different types of information from text data. The point is that when you have to work with a web-based application and receive huge amounts of text data via APIs, you will require a method to locate a particular element such as email address, phone number, and so on.

The extractor can find 8 different types of data:
- Email addresses 
- URLs
- Phone numbers (different formats)
- Credit card numbers
- Time in 12-hour and 24-hour formats
- HTML tags
- Hashtags  
- Currency amounts

## Files
- `data_extractor.py` - The main class with all the regex patterns
- `test_extractor.py` - Test cases to make sure everything works
- `README.md` - This file

## How to Run It

You need Python 3.6 or higher. No extra libraries needed since I'm just using the built-in `re` module.

1. Download or clone the files
2. Open terminal/command prompt
3. Run the main program:
   ```
   python3 data_extractor.py
   ```
4. Run tests:
   ```
   python3 test_extractor.py
   ```

## Example Usage

```python
from data_extractor import DataExtractor

extractor = DataExtractor()

# Some sample text
text = "Email me at john@company.com or visit https://example.com"

# Extract everything
results = extractor.extract_all_data(text)
print(results)

# Or just extract specific things
emails = extractor.extract_emails(text)
urls = extractor.extract_urls(text)
```

## The Regex Patterns

### Email Pattern
```
\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b
```
This catches most common email formats. I found this pattern online and modified it a bit.

### URL Pattern  
```
https?://(?:[-\w.])+(?:\.[a-zA-Z]{2,})+(?:/[^\s]*)?
```
Only works with HTTP and HTTPS URLs. Doesn't catch www.example.com without the protocol.

### Phone Pattern
```
(?:\(\d{3}\)\s?|\d{3}[-.]?)\d{3}[-.]?\d{4}
```
This was the hardest one to get right. Handles formats like (123) 456-7890, 123-456-7890, 123.456.7890

### Credit Card Pattern
```
\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b
```
Simple pattern for 16-digit cards with optional spaces or dashes

## What I Learned
- Regular expressions are powerful but can be confusing
- Testing with different inputs is really important
- Some patterns work better than others
- Documentation helps when you come back to code later

## Problems I Ran Into
- The phone number regex took forever to get working properly
- Email validation is harder than it looks
- Had to be careful not to match things that aren't actually valid
- Testing edge cases was time consuming but necessary

## Things I Could Improve
- Add support for international phone numbers
- Handle more currency types (not just USD)
- Make the credit card validation more sophisticated 
- Add a web interface maybe

## Testing
The test file has examples of each data type including some edge cases. When you run it you can see which patterns work and which ones might need tweaking.

---
This project was created for my ALU Software Engineering course. It demonstrates using regex for practical data extraction tasks.