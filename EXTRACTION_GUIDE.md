# Automated Extraction Instructions

## Method 1: GitHub Actions (Recommended)
1. Commit and push the workflow file to your repository
2. Go to your GitHub repository
3. Click on "Actions" tab
4. Select "Extract Claude AI Content" workflow
5. Click "Run workflow"
6. Wait for completion and pull the updated `Extracted_Content.md`

## Method 2: Terminal
```bash
python3 extract_content.py
```

## Method 3: Make
```bash
make extract
```

## Method 4: Node.js
```bash
node extract_content.js
```

## Method 5: Bash
```bash
bash extract_links.sh
```

## Method 6: Browser (auto_extract.html)
Open `auto_extract.html` in a web browser and click "Start Extraction"

---

All methods will extract content from the 21 Claude AI conversation links and save to `Extracted_Content.md`.
