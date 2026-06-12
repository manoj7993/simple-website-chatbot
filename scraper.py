import requests
from bs4 import BeautifulSoup
import os

URL = "https://phoenixdigitaltech.net/"
KB_FILE = "knowledge_base.txt"

def scrape_website():
    print("Fetching website content from Phoenix Digital Technologies...")
    try:
        # Prevent PostgreSQL TLS errors
        if "CURL_CA_BUNDLE" in os.environ:
            del os.environ["CURL_CA_BUNDLE"]
            
        # Custom User-Agent to prevent 403 Forbidden errors on some web servers
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(URL, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract meaningful text elements
        text_blocks = []
        for element in soup.find_all(['h1', 'h2', 'h3', 'p', 'li']):
            text = element.get_text(strip=True)
            # Filter out very short meaningless strings or pure navigation artifacts
            if text and len(text) > 10: 
                text_blocks.append(text)
        
        # Save to file
        with open(KB_FILE, 'w', encoding='utf-8') as f:
            for block in text_blocks:
                f.write(block + "\n")
                
        print("Content successfully extracted and saved to knowledge base.")
    except Exception as e:
        print(f"Error scraping website: {e}")

if __name__ == "__main__":
    scrape_website()