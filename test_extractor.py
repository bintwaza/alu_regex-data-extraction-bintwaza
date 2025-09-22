"""
Testing file for my data extractor
"""

from data_extractor import DataExtractor

def test_email_extraction():
    """Testing email patterns"""
    extractor = DataExtractor()
    
    test_cases = [
        "Contact me at john.doe@company.com",
        "Support available at support@example.co.uk", 
        "Invalid email: notanemail@",
        "Another email: user123@domain.org"
    ]
    
    print("=== Testing Emails ===")
    for i, test in enumerate(test_cases, 1):
        emails = extractor.extract_emails(test)
        print(f"Test {i}: '{test}'")
        print(f"Found: {emails}")
        print()

def test_url_extraction():
    """Test URL pattern"""
    extractor = DataExtractor()
    
    test_cases = [
        "Visit https://www.google.com for search",
        "Check out https://subdomain.example.org/page/info",
        "Not a URL: www.example.com",
        "Another URL: https://github.com/user/repo"
    ]
    
    print("=== Testing URL Extraction ===")
    for i, test in enumerate(test_cases, 1):
        urls = extractor.extract_urls(test)
        print(f"Test {i}: '{test}'")
        print(f"Found URLs: {urls}")
        print()

def test_phone_extraction():
    """Test phone number patterns"""
    extractor = DataExtractor()
    
    test_cases = [
        "Call me at (123) 456-7890",
        "Phone: 555-123-4567",
        "Contact: 123.456.7890",
        "Not a phone: 123-45-678"
    ]
    
    print("=== Testing Phone Number Extraction ===")
    for i, test in enumerate(test_cases, 1):
        phones = extractor.extract_phone_numbers(test)
        print(f"Test {i}: '{test}'")
        print(f"Found phones: {phones}")
        print()

def test_credit_card_extraction():
    """Test credit card patterns"""
    extractor = DataExtractor()
    
    test_cases = [
        "Card number: 1234 5678 9012 3456",
        "Payment: 9876-5432-1098-7654",
        "Invalid: 123 456 789",
        "Another card: 1111222233334444"
    ]
    
    print("=== Testing Credit Card Extraction ===")
    for i, test in enumerate(test_cases, 1):
        cards = extractor.extract_credit_cards(test)
        print(f"Test {i}: '{test}'")
        print(f"Found cards: {cards}")
        print()

def test_time_extraction():
    """Test time format patterns"""
    extractor = DataExtractor()
    
    test_cases = [
        "Meeting at 14:30 today",
        "Appointment at 2:30 PM",
        "Time: 09:15 or 9:15 AM",
        "Invalid time: 25:70"
    ]
    
    print("=== Testing Time Extraction ===")
    for i, test in enumerate(test_cases, 1):
        times = extractor.extract_time_formats(test)
        print(f"Test {i}: '{test}'")
        print(f"Found times: {times}")
        print()

def test_html_extraction():
    """Test HTML tag patterns"""
    extractor = DataExtractor()
    
    test_cases = [
        '<p>This is a paragraph</p>',
        '<div class="container">Content</div>',
        '<img src="image.jpg" alt="description">',
        'Not HTML: < invalid > tag'
    ]
    
    print("=== Testing HTML Tag Extraction ===")
    for i, test in enumerate(test_cases, 1):
        tags = extractor.extract_html_tags(test)
        print(f"Test {i}: '{test}'")
        print(f"Found tags: {tags}")
        print()

def test_hashtag_extraction():
    """Test hashtag patterns"""
    extractor = DataExtractor()
    
    test_cases = [
        "Follow us #ExampleCompany for updates",
        "Tags: #WebDev #Programming #Python",
        "Not hashtag: # space after",
        "Another: #ThisIsALongHashtag123"
    ]
    
    print("=== Testing Hashtag Extraction ===")
    for i, test in enumerate(test_cases, 1):
        hashtags = extractor.extract_hashtags(test)
        print(f"Test {i}: '{test}'")
        print(f"Found hashtags: {hashtags}")
        print()

def test_currency_extraction():
    """Test currency patterns"""
    extractor = DataExtractor()
    
    test_cases = [
        "Price: $19.99",
        "Total: $1,234.56",
        "Cost: $5",
        "Not currency: 19.99$"
    ]
    
    print("=== Testing Currency Extraction ===")
    for i, test in enumerate(test_cases, 1):
        amounts = extractor.extract_currency(test)
        print(f"Test {i}: '{test}'")
        print(f"Found amounts: {amounts}")
        print()

def run_all_tests():
    """Running all my test functions"""
    print("TESTING MY REGEX DATA EXTRACTOR")
    print("=" * 50)
    print()
    
    test_email_extraction()
    test_url_extraction() 
    test_phone_extraction()
    test_credit_card_extraction()
    test_time_extraction()
    test_html_extraction()
    test_hashtag_extraction()
    test_currency_extraction()
    
    print("=" * 50)
    print("Testing finished - hopefully everything works!")

if __name__ == "__main__":
    run_all_tests()