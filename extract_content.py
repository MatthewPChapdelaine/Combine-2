#!/usr/bin/env python3

import urllib.request
import re
from html.parser import HTMLParser
from datetime import datetime

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.skip_tags = ['script', 'style', 'noscript']
        self.skip_depth = 0
        
    def handle_starttag(self, tag, attrs):
        if tag in self.skip_tags:
            self.skip_depth += 1
            
    def handle_endtag(self, tag):
        if tag in self.skip_tags and self.skip_depth > 0:
            self.skip_depth -= 1
            
    def handle_data(self, data):
        if self.skip_depth == 0:
            text = data.strip()
            if text:
                self.text.append(text)
                
    def get_text(self):
        return '\n'.join(self.text)

# List of URLs
urls = [
    "https://claude.ai/share/8c08e9ea-0c83-4f21-9b30-2c0329a2f12b",
    "https://claude.ai/share/5dff410b-f108-400b-97dd-d7203de2ee37",
    "https://claude.ai/share/a2b7a641-5436-4fd1-9ee7-ddb62683b3d0",
    "https://claude.ai/share/e58ba961-c87d-4ed6-bcb7-451cea388e40",
    "https://claude.ai/share/6071a8fc-0294-4bcf-b8ee-8144b7247884",
    "https://claude.ai/share/34563067-03eb-4dee-8ac4-ac842c41e4f6",
    "https://claude.ai/share/d20675a2-abbe-4cb9-b722-30097ec64dfc",
    "https://claude.ai/share/6b6c4418-9e5f-4126-80f2-6e5f8327c75e",
    "https://claude.ai/share/27d5af5b-aceb-4ea5-a438-b8a90150139c",
    "https://claude.ai/share/228bccbe-dec5-4433-a58a-d179bea985a2",
    "https://claude.ai/share/b6e63e66-1a0c-421c-a11f-19440eacb5a3",
    "https://claude.ai/share/a2d1c1db-0bbe-42e9-8839-3b4569a78918",
    "https://claude.ai/share/a5d246f1-eaa2-4149-b00c-86be4f837f7c",
    "https://claude.ai/share/84a8c2ad-fdde-4961-844b-6c4376744be0",
    "https://claude.ai/share/efedd9c7-d74c-4213-93bf-e9129c57f812",
    "https://claude.ai/share/d906578b-c567-48ae-adf3-2fe322496f16",
    "https://claude.ai/share/53edece3-eba9-4c89-b799-5bca97210795",
    "https://claude.ai/share/b5982055-ee79-474b-9d2d-0c9818910fba",
    "https://claude.ai/share/d9073f65-ea10-4496-af36-cda8a80f7384",
    "https://claude.ai/share/bda47560-de1c-4ed6-9e8e-436f2d6c9761",
    "https://claude.ai/share/69cb3169-6031-426c-9f26-77c2adbfe17a"
]

output_file = "Extracted_Content.md"

with open(output_file, 'w', encoding='utf-8') as f:
    f.write("# Extracted Content from Claude AI Conversations\n\n")
    f.write(f"Extracted on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    f.write("---\n\n")
    
    for i, url in enumerate(urls, 1):
        print(f"Processing link {i}/{len(urls)}: {url}")
        
        f.write(f"## Link {i}: {url}\n\n")
        
        try:
            # Add a user agent to avoid being blocked
            req = urllib.request.Request(
                url,
                headers={
                    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
                }
            )
            
            with urllib.request.urlopen(req, timeout=10) as response:
                html_content = response.read().decode('utf-8')
                
                # Extract text using the parser
                parser = TextExtractor()
                parser.feed(html_content)
                text = parser.get_text()
                
                if text:
                    f.write(text + "\n\n")
                else:
                    f.write("*Content could not be extracted or page is empty/restricted*\n\n")
                    
        except Exception as e:
            print(f"Error processing {url}: {e}")
            f.write(f"*Error extracting content: {str(e)}*\n\n")
        
        f.write("---\n\n")

print(f"\nExtraction complete! Output saved to {output_file}")
