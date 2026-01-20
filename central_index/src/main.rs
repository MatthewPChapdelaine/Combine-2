use central_index::{ExpansionPack, NavigationState, render_ui, handle_input};
use crossterm::{
    event::{self, Event, KeyCode, KeyEvent},
    execute,
    terminal::{disable_raw_mode, enable_raw_mode, EnterAlternateScreen, LeaveAlternateScreen},
};
use std::io::{self, stdout};
use std::fs;

fn main() -> io::Result<()> {
    // Load all available expansion packs
    let expansions = load_expansions()?;
    
    // Initialize terminal
    enable_raw_mode()?;
    let mut stdout = stdout();
    execute!(stdout, EnterAlternateScreen)?;
    
    // Create navigation state
    let mut nav_state = NavigationState {
        selected_index: 0,
        expansions,
        viewing_content: false,
    };
    
    // Main game loop
    loop {
        // Render the current UI
        render_ui(&nav_state)?;
        
        // Handle input
        if event::poll(std::time::Duration::from_millis(100))? {
            if let Event::Key(key_event) = event::read()? {
                match handle_input(&mut nav_state, key_event) {
                    Ok(should_continue) => {
                        if !should_continue {
                            break;
                        }
                    }
                    Err(e) => eprintln!("Input error: {}", e),
                }
            }
        }
    }
    
    // Cleanup terminal
    disable_raw_mode()?;
    execute!(stdout, LeaveAlternateScreen)?;
    
    Ok(())
}

fn load_expansions() -> io::Result<Vec<ExpansionPack>> {
    let mut expansions = Vec::new();
    
    // Scan the expansions directory
    let expansions_dir = "../expansions";
    if let Ok(entries) = fs::read_dir(expansions_dir) {
        for entry in entries.flatten() {
            if entry.file_type()?.is_dir() {
                // Look for manifest.json in each directory
                let manifest_path = entry.path().join("manifest.json");
                if manifest_path.exists() {
                    if let Ok(manifest_content) = fs::read_to_string(&manifest_path) {
                        if let Ok(expansion) = serde_json::from_str::<ExpansionPack>(&manifest_content) {
                            expansions.push(expansion);
                        }
                    }
                }
            }
        }
    }
    
    // Sort by ID
    expansions.sort_by_key(|e| e.id);
    
    Ok(expansions)
}
