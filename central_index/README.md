# Combine Central Index - Interactive Navigation System

A Rust-based terminal UI for navigating the Combine doctoral research collection.

## Building and Running

```bash
cd central_index
cargo build --release
cargo run
```

## Architecture

- **Main Game**: Terminal-based navigation interface using crossterm
- **Expansion System**: Each research document is a loadable expansion pack
- **Dynamic Loading**: Automatically discovers expansion packs in `../expansions/` directory

## Controls

- **↑/↓**: Navigate through expansion packs
- **Enter**: View selected expansion content
- **ESC**: Return to main menu
- **Q**: Quit application

## Adding New Expansions

1. Create a new folder in `expansions/` with format: `XX-topic-name/`
2. Add a `manifest.json` file
3. Add the content markdown file
4. Restart the application to load new content

## Manifest Format

```json
{
  "id": 1,
  "title": "Research Title",
  "discipline": "Field of Study",
  "description": "Brief description",
  "content_file": "content.md",
  "source_url": "https://..."
}
```
