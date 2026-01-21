# Combine: Doctoral Research Navigation System

A modular content system for exploring doctoral-level research conversations. Available as both a terminal-based Rust application and a **GDevelop 5 game engine extension** that can be integrated into any game theme.

## Project Structure

```
Combine-2/
├── central_index/          # Rust terminal navigation game
│   ├── src/
│   │   ├── main.rs        # Entry point
│   │   └── lib.rs         # Core navigation logic
│   ├── Cargo.toml
│   └── README.md
├── gdevelop-extension/     # GDevelop 5 loadable module ⭐ NEW
│   ├── extension.json     # Import this into GDevelop
│   ├── combineresearchtools.js  # Runtime code
│   ├── examples/          # Example scene configurations
│   └── README.md          # GDevelop usage guide
├── expansions/            # Modular content packs (21 total)
│   ├── 01-Questioning-AI-Consciousness/
│   ├── 02-Converting-Game-Design-Document-to-Code/
│   └── ... (and more)
├── conversations/         # Original source files
└── create_expansion_packs.py  # Setup script
```

## Quick Start

### Option A: GDevelop 5 Extension (Recommended for Game Development)

1. **Create Expansion Packs**
   ```bash
   python3 create_expansion_packs.py
   ```

2. **Import into GDevelop**
   - Open your GDevelop 5 project
   - Go to **Project Manager** → **Functions/Behaviors** → **Create or search for new extensions**
   - Click **Import extension** → Choose `gdevelop-extension/extension.json`
   - Start using the Content Navigator behavior and functions

3. **See Examples**
   - Check `gdevelop-extension/README.md` for detailed usage
   - Review `gdevelop-extension/examples/` for scene configurations

### Option B: Terminal Application (Rust)

1. **Create Expansion Packs**
   ```bash
   python3 create_expansion_packs.py
   ```

2. **Build and Run**
   ```bash
   cd central_index
   cargo run
   ```

3. **Controls**
   - `↑/↓`: Navigate | `Enter`: View | `ESC`: Back | `Q`: Quit

## Features

- **21 modular expansion packs** covering doctoral-level research topics
- **GDevelop 5 extension** for game integration (behaviors, actions, conditions)
- **Theme-agnostic design** - works with any game genre (RPG, quiz, adventure, etc.)
- **Dynamic content loading** system with metadata and full text access
- **Multiple interfaces**: Terminal UI (Rust) and Game Engine (GDevelop)
- Clean metadata and source attribution

## Use Cases for GDevelop Extension

- **Educational Games**: Quiz systems, study aids, interactive textbooks
- **RPG Elements**: In-game books, scrolls, research notes
- **Museum Simulators**: Exhibit information, interactive displays
- **Adventure Games**: Collectible knowledge, database entries
- **Narrative Experiences**: Story-driven content exploration
