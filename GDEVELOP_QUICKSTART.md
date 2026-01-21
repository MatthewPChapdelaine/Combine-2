# GDevelop 5 Integration Guide

Quick reference for integrating Combine Research into your GDevelop game.

## Installation
1. Import `gdevelop-extension/extension.json` into your project
2. Extension will appear as "CombineResearch" in your functions list

## Basic Implementation (3 Steps)

### Step 1: Create Menu Scene
```
Objects:
- GameManager (invisible sprite, 1x1px)
- MenuItemText (x21 instances)

Events:
- At beginning: CombineResearch → Load all expansion pack metadata
- For each item: Set text to CombineResearch::GetExpansionTitle(ItemIndex)
- On click: Save item ID to global variable, change to ContentViewer scene
```

### Step 2: Create Content Viewer Scene
```
Objects:
- GameManager (with ContentNavigator behavior)
- TitleText, DisciplineText, ContentText

Events:
- At beginning: GameManager → Load expansion pack GlobalVariable(SelectedID)
- When loaded: Display title, discipline, and content from behavior expressions
```

### Step 3: Test
- Run game
- Click menu items
- Content displays automatically

## Example Game Types

| Game Type | Implementation |
|-----------|----------------|
| **Quiz Game** | Random expansion → Extract discipline → Generate questions |
| **RPG** | Expansions as in-game books/scrolls |
| **Educational** | Study mode with progress tracking |
| **Adventure** | Collectible knowledge fragments |
| **Museum** | Interactive exhibit displays |

## Key Functions

**Global Functions:**
- `LoadAllExpansions()` - Initialize system
- `GetExpansionCount()` - Returns 21
- `GetExpansionTitle(id)` - Get title by ID
- `GetExpansionDiscipline(id)` - Get discipline
- `GetExpansionDescription(id)` - Get description

**ContentNavigator Behavior:**
- `LoadExpansionPack(id)` - Load specific pack
- `GetCurrentTitle()` - Current pack title
- `GetCurrentDiscipline()` - Current discipline
- `GetCurrentDescription()` - Current description
- `GetCurrentContent()` - Full markdown content
- `IsLoaded()` - Check if pack loaded

## Full Documentation
See `gdevelop-extension/README.md` for complete examples and advanced usage.
