.PHONY: extract clean

extract:
	@echo "Starting automated content extraction..."
	@python3 extract_content.py || node extract_content.js || bash extract_links.sh
	@echo "Extraction complete!"

clean:
	@rm -f Extracted_Content.md
	@echo "Cleaned up extracted content"

help:
	@echo "Available commands:"
	@echo "  make extract  - Run automated content extraction"
	@echo "  make clean    - Remove extracted content file"
