# Combine Research System - Architecture Overview

## System Design

The Combine Research system is now a **dual-platform** project:

1. **Terminal Application** (Rust) - For developers and researchers
2. **GDevelop 5 Extension** (JavaScript) - For game developers and educators

Both platforms share the same modular expansion pack architecture.

## Core Architecture

### Expansion Pack Structure
Each of 21 expansion packs contains:
- `manifest.json` - Metadata (ID, title, discipline, description, source)
- `content.md` - Full research conversation content

### Data Flow

```
Expansion Packs (21 JSON + MD files)
         ↓
    Central Index
         ↓
    ┌────────┴────────┐
    ↓                 ↓
Rust Terminal UI   GDevelop Extension
(crossterm)        (JavaScript runtime)
    ↓                 ↓
Terminal User      Game Player
```

## GDevelop Extension Architecture

### Components

1. **extension.json** (Manifest)
   - Defines behaviors, actions, conditions, expressions
   - Declares metadata and API surface
   - No actual code - just structure

2. **combineresearchtools.js** (Runtime)
   - Implements all functionality
   - Manages state and data loading
   - Provides behavior classes

3. **ContentNavigator Behavior**
   - Attached to game objects
   - Maintains current expansion state
   - Provides per-object content access

### API Design

**Global Functions** (Namespace: `CombineResearch`)
- Operate on all expansion packs
- No object dependency
- Used for menus, lists, metadata queries

**Behavior Methods** (Object-specific)
- Operate on current loaded expansion
- Attached to specific objects
- Used for content display, navigation

### Integration Pattern

```
Game Scene
    ↓
GameManager Object
    ↓
ContentNavigator Behavior (attached)
    ↓
Load Expansion Pack (action)
    ↓
Display Content (expressions)
```

## Use Cases by Game Genre

### Educational/Quiz Games
- Random expansion selection
- Question generation from metadata
- Progress tracking across all 21 packs

### RPG/Adventure
- Books as expansion packs
- Discovery mechanics
- Knowledge-based progression

### Museum/Exhibition
- Interactive displays
- Detailed information panels
- Multi-topic exploration

### Narrative Experiences
- Story-driven content
- Sequential unlocking
- Thematic organization

## Extension vs Terminal Differences

| Feature | Terminal (Rust) | GDevelop Extension |
|---------|----------------|-------------------|
| Platform | Linux/Mac/Windows CLI | Web/Desktop/Mobile |
| Interface | Keyboard navigation | Visual game scenes |
| Content Loading | File system (direct) | Embedded metadata |
| Customization | Code modification | Visual events |
| Target User | Developers/Researchers | Game players |
| Distribution | Binary executable | Browser/app bundle |

## Technical Decisions

### Why JavaScript for Extension?
- GDevelop runtime is JavaScript-based
- Direct integration with game loop
- No compilation step needed

### Why Embedded Metadata?
- Simplifies deployment
- No external file dependencies
- Works in browser environment
- Can be extended to load external files

### Why Behavior Pattern?
- Object-oriented approach
- Multiple content viewers in same scene
- State isolation per object
- Familiar GDevelop pattern

## Future Enhancements

### Phase 1 (Current)
- ✅ Basic metadata access
- ✅ Content loading
- ✅ Example scenes

### Phase 2 (Planned)
- [ ] Full content file loading
- [ ] Search/filter functions
- [ ] Bookmark system
- [ ] Progress tracking

### Phase 3 (Advanced)
- [ ] Markdown renderer
- [ ] Cross-references between packs
- [ ] User annotations
- [ ] Export functionality

## File Organization

```
gdevelop-extension/
├── extension.json              # GDevelop manifest (import this)
├── combineresearchtools.js     # Runtime implementation
├── README.md                   # User documentation
└── examples/                   # Scene templates
    ├── menu-system.json       # Navigation example
    ├── content-viewer.json    # Display example
    └── quiz-game.json         # Interactive example
```

## Maintenance

### Adding New Expansion Packs
1. Create new folder in `expansions/`
2. Add `manifest.json` and `content.md`
3. Update `combineresearchtools.js` metadata array
4. Increment extension version in `extension.json`

### Updating Existing Content
1. Modify files in `expansions/XX-Topic/`
2. Update metadata in `combineresearchtools.js` if changed
3. Run `./package-gdevelop-extension.sh` to create new package

### Version Management
- Follow semantic versioning (X.Y.Z)
- Document changes in git commits
- Update `version` field in `extension.json`

## Testing Strategy

### Terminal Application
```bash
cd central_index
cargo test
cargo run
```

### GDevelop Extension
1. Import into test project
2. Create simple scene with examples
3. Preview in browser
4. Test all actions/conditions/expressions

## Distribution

### Terminal App
- Compile with `cargo build --release`
- Distribute binary for each platform

### GDevelop Extension
- Run `./package-gdevelop-extension.sh`
- Distribute zip file
- Optional: Submit to GDevelop Community Extensions

## Support and Documentation

- Main README: Project overview
- GDevelop README: Extension usage
- GDEVELOP_QUICKSTART: Quick reference
- Example JSONs: Implementation patterns
- This file: Architecture details
