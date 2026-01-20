const https = require('https');
const fs = require('fs');

const urls = [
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
];

const outputFile = 'Extracted_Content.md';

function fetchUrl(url) {
    return new Promise((resolve, reject) => {
        https.get(url, {
            headers: {
                'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
            }
        }, (res) => {
            let data = '';
            
            res.on('data', (chunk) => {
                data += chunk;
            });
            
            res.on('end', () => {
                resolve(data);
            });
        }).on('error', (err) => {
            reject(err);
        });
    });
}

function extractText(html) {
    // Remove script and style tags
    let text = html.replace(/<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>/gi, '');
    text = text.replace(/<style\b[^<]*(?:(?!<\/style>)<[^<]*)*<\/style>/gi, '');
    
    // Remove HTML tags
    text = text.replace(/<[^>]+>/g, ' ');
    
    // Decode HTML entities
    text = text.replace(/&nbsp;/g, ' ');
    text = text.replace(/&amp;/g, '&');
    text = text.replace(/&lt;/g, '<');
    text = text.replace(/&gt;/g, '>');
    text = text.replace(/&quot;/g, '"');
    text = text.replace(/&#39;/g, "'");
    
    // Clean up whitespace
    text = text.replace(/\s+/g, ' ').trim();
    
    return text;
}

async function main() {
    let output = '# Extracted Content from Claude AI Conversations\n\n';
    output += `Extracted on: ${new Date().toISOString()}\n\n`;
    output += '---\n\n';
    
    for (let i = 0; i < urls.length; i++) {
        const url = urls[i];
        console.log(`Processing link ${i + 1}/${urls.length}: ${url}`);
        
        output += `## Link ${i + 1}: ${url}\n\n`;
        
        try {
            const html = await fetchUrl(url);
            const text = extractText(html);
            
            if (text && text.length > 100) {
                // Only take first 5000 characters to keep file manageable
                output += text.substring(0, 5000) + '\n\n';
                if (text.length > 5000) {
                    output += '*[Content truncated for brevity]*\n\n';
                }
            } else {
                output += '*Content could not be extracted or page is empty/restricted*\n\n';
            }
        } catch (error) {
            console.error(`Error fetching ${url}:`, error.message);
            output += `*Error extracting content: ${error.message}*\n\n`;
        }
        
        output += '---\n\n';
        
        // Small delay to avoid rate limiting
        await new Promise(resolve => setTimeout(resolve, 1000));
    }
    
    fs.writeFileSync(outputFile, output, 'utf8');
    console.log(`\nExtraction complete! Output saved to ${outputFile}`);
}

main().catch(console.error);
