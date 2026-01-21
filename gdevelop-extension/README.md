# GDevelop 5 Extension: Combine Research Content System

This folder contains the GDevelop 5 extension that transforms the Combine Research system into a loadable module for any GDevelop game.

## Installation

### Method 1: Direct Import
1. Open your GDevelop 5 project
2. Go to **Project Manager** → **Functions/Behaviors** → **Create or search for new extensions**
3. Click **Import extension** → **Choose a file**
4. Select `extension.json` from this folder
5. The extension will be added to your project

### Method 2: Extension Manager (recommended for sharing)
1. Package this extension as a zip file
2. Share via GDevelop Community Extensions
3. Users can search for "Combine Research" in the Extension Manager

## Features

### Global Functions
- **Load All Expansion Metadata**: Initialize all 21 expansion packs
- **Get Expansion Count**: Returns total number of available packs (21)
- **Get Expansion Title**: Retrieve title by ID (1-21)
- **Get Expansion Discipline**: Retrieve discipline by ID
- **Get Expansion Description**: Retrieve description by ID

### Content Navigator Behavior
Attach this behavior to any object (typically a UI element or game manager) to enable content loading:

- **Load Expansion Pack**: Load a specific pack by ID
- **Get Current Title**: Retrieve loaded pack's title
- **Get Current Description**: Retrieve loaded pack's description
- **Get Current Discipline**: Retrieve loaded pack's discipline
- **Get Current Content**: Retrieve full markdown content
- **Is Loaded**: Check if content is currently loaded

## Usage Examples

### Example 1: Menu System
```
// At the beginning of the scene
Actions: Load all expansion pack metadata

// For each menu item (1-21)
Conditions: None
Actions: 
  - Set text of TitleText to CombineResearch::GetExpansionTitle(MenuItem.ID)
  - Set text of DisciplineText to CombineResearch::GetExpansionDiscipline(MenuItem.ID)

// When player clicks a menu item
Conditions: Mouse button pressed on MenuItem
Actions:
  - GameManager with ContentNavigator: Load expansion pack MenuItem.ID
  - Change scene to "ContentViewer"
```

### Example 2: Interactive Library
```
// In the library scene
Conditions: At the beginning of the scene
Actions: 
  - GameManager with ContentNavigator: Load expansion pack GlobalVariable(SelectedExpansionID)

Conditions: GameManager with ContentNavigator: Is loaded
Actions:
  - Set text of TitleDisplay to GameManager.ContentNavigator::GetCurrentTitle()
  - Set text of ContentDisplay to GameManager.ContentNavigator::GetCurrentContent()
  - Set text of DisciplineTag to GameManager.ContentNavigator::GetCurrentDiscipline()
```

### Example 3: Quiz/Educational Game
```
// Random expansion selector
Actions:
  - Set GlobalVariable(RandomID) to Random(21) + 1
  - GameManager with ContentNavigator: Load expansion pack GlobalVariable(RandomID)
  
Conditions: GameManager with ContentNavigator: Is loaded
Actions:
  - Ask question based on GameManager.ContentNavigator::GetCurrentDiscipline()
  - Award points for correct answers
```

## Integration with Game Themes

This extension is designed to be theme-agnostic. You can integrate it into:

- **RPG**: Expansion packs as in-game books/scrolls
- **Adventure**: Research notes found in the environment
- **Educational**: Study materials in a virtual classroom
- **Museum Simulator**: Exhibits with detailed information
- **Space Exploration**: Database entries for discovered phenomena
- **Mystery/Detective**: Case files and research documents

## File Structure

```
gdevelop-extension/
├── extension.json              # Extension manifest (import this)
├── combineresearchtools.js     # JavaScript runtime code
├── README.md                   # This file
└── examples/                   # Example scene configurations
    ├── menu-system.json
    ├── content-viewer.json
    └── quiz-game.json
```

## Properties

### ContentNavigator Behavior Properties
- **Expansions Base Path**: Path to the expansions folder (default: `../expansions`)
  - Adjust this if you package the expansion packs with your game

## Advanced Usage

### Loading External Content
To load actual content files from the expansion packs:

1. Include the `expansions/` folder in your game's resources
2. Set the "Expansions Base Path" property to the correct relative path
3. Use the File System extension to load `manifest.json` and `content.md` files
4. Parse the loaded content into your game's UI

### Custom Content Parsing
The extension provides raw markdown content. To display it properly:

1. Use BBText objects for basic formatting
2. Integrate a markdown parser library for rich formatting
3. Create custom rendering logic for your game's style

## Compatibility

- **GDevelop Version**: 5.0.0-beta140 or later
- **Platforms**: Web, Desktop, Mobile
- **Dependencies**: None (standalone extension)

## License

Part of the Combine Research System. See main repository for license details.

## Support

For issues or questions:
1. Check the main project README
2. Review example scenes in the `examples/` folder
3. Consult GDevelop documentation for extension usage
