import re

class DataExtractor:
    """
    Data extractor using regex patterns
    """
    
    def __init__(self):
        
        self.patterns = {
            'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            'url': r'https?://(?:[-\w.])+(?:\.[a-zA-Z]{2,})+(?:/[^\s]*)?',
            'phone': r'(?:\(\d{3}\)\s?|\d{3}[-.]?)\d{3}[-.]?\d{4}',
            'credit_card': r'\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b',
            'time_24h': r'\b(?:[01]?\d|2[0-3]):[0-5]\d\b',
            'time_12h': r'\b(?:1[0-2]|0?[1-9]):[0-5]\d\s?(?:AM|PM|am|pm)\b',
            'html_tags': r'<[^>]+>',
            'hashtags': r'#[A-Za-z0-9_]+',
            'currency': r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?'  # only handles USD for now
        }
    
    def extract_emails(self, text):
        emails = re.findall(self.patterns['email'], text)
        return emails
    
    def extract_urls(self, text):
        urls = re.findall(self.patterns['url'], text)
        return urls
    
    def extract_phone_numbers(self, text):
        phones = re.findall(self.patterns['phone'], text)
        return phones
    
    def extract_credit_cards(self, text):
        cards = re.findall(self.patterns['credit_card'], text)
        return cards
    
    def extract_time_formats(self, text):
        time_24h = re.findall(self.patterns['time_24h'], text)
        time_12h = re.findall(self.patterns['time_12h'], text)
        
        return {
            '24_hour': time_24h,
            '12_hour': time_12h
        }
    
    def extract_html_tags(self, text):
        tags = re.findall(self.patterns['html_tags'], text)
        return tags
    
    def extract_hashtags(self, text):
        hashtags = re.findall(self.patterns['hashtags'], text)
        return hashtags
    
    def extract_currency(self, text):
        amounts = re.findall(self.patterns['currency'], text)
        return amounts
    
    def extract_all_data(self, text):
        # Main function that extracts everything at once
        extracted_data = {
            'emails': self.extract_emails(text),
            'urls': self.extract_urls(text),
            'phone_numbers': self.extract_phone_numbers(text),
            'credit_cards': self.extract_credit_cards(text),
            'time_formats': self.extract_time_formats(text),
            'html_tags': self.extract_html_tags(text),
            'hashtags': self.extract_hashtags(text),
            'currency': self.extract_currency(text)
        }
        
        return extracted_data


def main():
    # Testing the extractor with some sample data
    
    sample_text = """
    TechMart Customer Support: Reach our team at help@techmart.online or billing@support.techmart.co.za
    Browse our product catalog at https://www.techmart.online or check reviews at https://reviews.techmart.online/products
    
    Order inquiries: Call (555) 987-6543 or text 208.555.3421 for faster response times.
    Payment methods accepted: Visa 4532 1234 5678 9012 or MasterCard 5678-9012-3456-7890
    
    Live chat available from 08:45 until 6:30 PM every weekday. Weekend support starts at 10:00.
    
    <section id="deals">
        <h2>Today's Special Offers</h2>
        <div class="product-card" data-id="laptop-001">
            <img src="laptop-gaming.png" alt="High Performance Gaming Laptop">
        </div>
    </section>
    
    Share your purchases with us using #TechMartFinds #StudentDeals #TechShopping
    
    Flash Sale: Gaming headsets from $45.99, premium laptops starting at $2,199.00
    Limited time: Use code SAVE20 for additional savings on orders over $500.00
    """
    
    extractor = DataExtractor()
    
    print("=== Data Extraction Demo ===")
    print()
    print("Sample API response being processed:")
    print("-" * 60)
    print(sample_text)
    print("-" * 60)
    
    # Extract all the data
    results = extractor.extract_all_data(sample_text)
    
    print()
    print("=== RESULTS ===")
    print()
    
    print("Email Addresses:")
    if results['emails']:
        for email in results['emails']:
            print(f"  - {email}")
    else:
        print("  None found")
    
    print()
    print("URLs:")
    if results['urls']:
        for url in results['urls']:
            print(f"  - {url}")
    else:
        print("  None found")
    
    print()
    print("Phone Numbers:")
    if results['phone_numbers']:
        for phone in results['phone_numbers']:
            print(f"  - {phone}")
    else:
        print("  None found")
    
    print()
    print("Credit Cards:")
    if results['credit_cards']:
        for card in results['credit_cards']:
            print(f"  - {card}")
    else:
        print("  None found")
    
    print()
    print("Time Formats:")
    if results['time_formats']['24_hour']:
        print("  24-hour:")
        for time in results['time_formats']['24_hour']:
            print(f"    - {time}")
    if results['time_formats']['12_hour']:
        print("  12-hour:")
        for time in results['time_formats']['12_hour']:
            print(f"    - {time}")
    if not results['time_formats']['24_hour'] and not results['time_formats']['12_hour']:
        print("  None found")
    
    print()
    print("HTML Tags:")
    if results['html_tags']:
        for tag in results['html_tags'][:5]:  
            print(f"  - {tag}")
        if len(results['html_tags']) > 5:
            print(f"  ... and {len(results['html_tags']) - 5} more")
    else:
        print("  None found")
    
    print()
    print("Hashtags:")
    if results['hashtags']:
        for hashtag in results['hashtags']:
            print(f"  - {hashtag}")
    else:
        print("  None found")
    
    print()
    print("Currency:")
    if results['currency']:
        for amount in results['currency']:
            print(f"  - {amount}")
    else:
        print("  None found")
    
    # Summary
    print()
    print("Summary:")
    total_found = (len(results['emails']) + len(results['urls']) + 
                  len(results['phone_numbers']) + len(results['credit_cards']) + 
                  len(results['time_formats']['24_hour']) + len(results['time_formats']['12_hour']) +
                  len(results['html_tags']) + len(results['hashtags']) + len(results['currency']))
    
    print(f"Total items extracted: {total_found}")
    print("Extraction completed successfully!")


if __name__ == "__main__":
    main()