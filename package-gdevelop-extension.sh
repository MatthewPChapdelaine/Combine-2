#!/bin/bash
# Package the GDevelop 5 extension for distribution

echo "📦 Packaging Combine Research GDevelop Extension..."

# Create package directory
PACKAGE_DIR="gdevelop-extension-package"
rm -rf "$PACKAGE_DIR"
mkdir -p "$PACKAGE_DIR"

# Copy extension files
cp gdevelop-extension/extension.json "$PACKAGE_DIR/"
cp gdevelop-extension/combineresearchtools.js "$PACKAGE_DIR/"
cp gdevelop-extension/README.md "$PACKAGE_DIR/"
cp -r gdevelop-extension/examples "$PACKAGE_DIR/"

# Copy expansion packs
mkdir -p "$PACKAGE_DIR/expansions"
cp -r expansions/* "$PACKAGE_DIR/expansions/"

# Create quickstart guide
cp GDEVELOP_QUICKSTART.md "$PACKAGE_DIR/"

# Create zip archive
cd "$PACKAGE_DIR"
zip -r "../CombineResearch-GDevelop-Extension.zip" .
cd ..

echo "✅ Package created: CombineResearch-GDevelop-Extension.zip"
echo ""
echo "📋 Package contains:"
echo "   - extension.json (import this file)"
echo "   - combineresearchtools.js (runtime)"
echo "   - README.md (full documentation)"
echo "   - examples/ (scene configurations)"
echo "   - expansions/ (all 21 content packs)"
echo "   - GDEVELOP_QUICKSTART.md (quick reference)"
echo ""
echo "🚀 To use:"
echo "   1. Extract the zip file"
echo "   2. In GDevelop: Project → Functions/Behaviors → Import extension"
echo "   3. Select extension.json"
echo "   4. Start creating!"
