#!/bin/bash

# Array of URLs
urls=(
    "https://claude.ai/share/8c08e9ea-0c83-4f21-9b30-2c0329a2f12b"
    "https://claude.ai/share/5dff410b-f108-400b-97dd-d7203de2ee37"
    "https://claude.ai/share/a2b7a641-5436-4fd1-9ee7-ddb62683b3d0"
    "https://claude.ai/share/e58ba961-c87d-4ed6-bcb7-451cea388e40"
    "https://claude.ai/share/6071a8fc-0294-4bcf-b8ee-8144b7247884"
    "https://claude.ai/share/34563067-03eb-4dee-8ac4-ac842c41e4f6"
    "https://claude.ai/share/d20675a2-abbe-4cb9-b722-30097ec64dfc"
    "https://claude.ai/share/6b6c4418-9e5f-4126-80f2-6e5f8327c75e"
    "https://claude.ai/share/27d5af5b-aceb-4ea5-a438-b8a90150139c"
    "https://claude.ai/share/228bccbe-dec5-4433-a58a-d179bea985a2"
    "https://claude.ai/share/b6e63e66-1a0c-421c-a11f-19440eacb5a3"
    "https://claude.ai/share/a2d1c1db-0bbe-42e9-8839-3b4569a78918"
    "https://claude.ai/share/a5d246f1-eaa2-4149-b00c-86be4f837f7c"
    "https://claude.ai/share/84a8c2ad-fdde-4961-844b-6c4376744be0"
    "https://claude.ai/share/efedd9c7-d74c-4213-93bf-e9129c57f812"
    "https://claude.ai/share/d906578b-c567-48ae-adf3-2fe322496f16"
    "https://claude.ai/share/53edece3-eba9-4c89-b799-5bca97210795"
    "https://claude.ai/share/b5982055-ee79-474b-9d2d-0c9818910fba"
    "https://claude.ai/share/d9073f65-ea10-4496-af36-cda8a80f7384"
    "https://claude.ai/share/bda47560-de1c-4ed6-9e8e-436f2d6c9761"
    "https://claude.ai/share/69cb3169-6031-426c-9f26-77c2adbfe17a"
)

# Output file
output_file="Extracted_Content.md"

# Clear the output file
> "$output_file"

echo "# Extracted Content from Claude AI Conversations" >> "$output_file"
echo "" >> "$output_file"
echo "Extracted on: $(date)" >> "$output_file"
echo "" >> "$output_file"
echo "---" >> "$output_file"
echo "" >> "$output_file"

# Counter
counter=1

# Loop through each URL
for url in "${urls[@]}"; do
    echo "Processing link $counter: $url"
    
    echo "## Link $counter: $url" >> "$output_file"
    echo "" >> "$output_file"
    
    # Fetch the page content
    html_content=$(curl -s "$url")
    
    # Try to extract text content using basic HTML parsing
    # This will extract text from common HTML tags
    text_content=$(echo "$html_content" | \
        sed 's/<script[^>]*>.*<\/script>//g' | \
        sed 's/<style[^>]*>.*<\/style>//g' | \
        sed 's/<[^>]*>//g' | \
        sed 's/&nbsp;/ /g' | \
        sed 's/&amp;/\&/g' | \
        sed 's/&lt;/</g' | \
        sed 's/&gt;/>/g' | \
        sed 's/&quot;/"/g' | \
        sed "s/&apos;/'/g" | \
        grep -v '^[[:space:]]*$' | \
        head -500)
    
    if [ -n "$text_content" ]; then
        echo "$text_content" >> "$output_file"
    else
        echo "*Content could not be extracted or page is empty/restricted*" >> "$output_file"
    fi
    
    echo "" >> "$output_file"
    echo "---" >> "$output_file"
    echo "" >> "$output_file"
    
    counter=$((counter + 1))
    
    # Small delay to avoid rate limiting
    sleep 1
done

echo "Extraction complete! Output saved to $output_file"
