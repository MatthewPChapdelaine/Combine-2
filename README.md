# Combine: Doctoral Research Navigation System

An interactive terminal-based navigation system for exploring doctoral-level research conversations, built in Rust with a modular expansion pack architecture.

## Project Structure

```
Combine-2/
├── central_index/          # Main Rust navigation game
│   ├── src/
│   │   ├── main.rs        # Entry point
│   │   └── lib.rs         # Core navigation logic
│   ├── Cargo.toml
│   └── README.md
├── expansions/            # Modular content packs (21 total)
│   ├── 01-Questioning-AI-Consciousness/
│   ├── 02-Converting-Game-Design-Document-to-Code/
│   └── ... (and more)
├── conversations/         # Original source files
└── create_expansion_packs.py  # Setup script
```

## Quick Start

### 1. Create Expansion Packs
```bash
python3 create_expansion_packs.py
```

### 2. Build and Run
```bash
cd central_index
cargo run
```

## Controls

- `↑/↓`: Navigate | `Enter`: View | `ESC`: Back | `Q`: Quit

## Features

- Interactive terminal UI with keyboard navigation
- 21 modular expansion packs covering doctoral-level research
- Dynamic content loading system
- Clean metadata and source attribution
