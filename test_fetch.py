#!/usr/bin/env python3
"""
Quick test to fetch a single URL and see what content is available
"""
import sys

try:
    import urllib.request
    
    url = "https://claude.ai/share/8c08e9ea-0c83-4f21-9b30-2c0329a2f12b"
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0'}
    )
    
    with urllib.request.urlopen(req, timeout=10) as response:
        content = response.read().decode('utf-8')
        print(content[:2000])  # Print first 2000 chars
        
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
