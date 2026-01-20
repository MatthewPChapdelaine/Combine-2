use serde::{Deserialize, Serialize};
use crossterm::{
    cursor,
    event::KeyCode,
    execute,
    style::{Color, Print, ResetColor, SetForegroundColor},
    terminal::{self, ClearType},
};
use std::io::{self, stdout, Write};
use std::fs;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ExpansionPack {
    pub id: u32,
    pub title: String,
    pub discipline: String,
    pub description: String,
    pub content_file: String,
    pub source_url: String,
}

pub struct NavigationState {
    pub selected_index: usize,
    pub expansions: Vec<ExpansionPack>,
    pub viewing_content: bool,
}

pub fn render_ui(state: &NavigationState) -> io::Result<()> {
    let mut stdout = stdout();
    
    // Clear screen
    execute!(
        stdout,
        terminal::Clear(ClearType::All),
        cursor::MoveTo(0, 0)
    )?;
    
    if state.viewing_content {
        render_content_view(state)?;
    } else {
        render_main_menu(state)?;
    }
    
    stdout.flush()?;
    Ok(())
}

fn render_main_menu(state: &NavigationState) -> io::Result<()> {
    let mut stdout = stdout();
    
    // Header
    execute!(
        stdout,
        SetForegroundColor(Color::Cyan),
        Print("╔═════════════════════════════════════════════════════════════════════════╗\n"),
        Print("║              COMBINE: Doctoral Research Navigation System              ║\n"),
        Print("║                     Interactive Knowledge Explorer                      ║\n"),
        Print("╚═════════════════════════════════════════════════════════════════════════╝\n"),
        ResetColor
    )?;
    
    execute!(
        stdout,
        Print("\n"),
        SetForegroundColor(Color::Yellow),
        Print(format!("  {} Expansion Packs Available\n\n", state.expansions.len())),
        ResetColor
    )?;
    
    // List expansion packs
    for (idx, expansion) in state.expansions.iter().enumerate() {
        let is_selected = idx == state.selected_index;
        
        if is_selected {
            execute!(
                stdout,
                SetForegroundColor(Color::Green),
                Print("  ► ")
            )?;
        } else {
            execute!(
                stdout,
                Print("    ")
            )?;
        }
        
        execute!(
            stdout,
            Print(format!("[{:02}] ", expansion.id)),
            SetForegroundColor(if is_selected { Color::White } else { Color::Grey }),
            Print(&expansion.title),
            Print("\n"),
            Print(format!("       {}\n", expansion.discipline)),
            ResetColor
        )?;
        
        if is_selected {
            execute!(
                stdout,
                SetForegroundColor(Color::DarkGrey),
                Print(format!("       {}\n", expansion.description)),
                ResetColor
            )?;
        }
        
        execute!(stdout, Print("\n"))?;
    }
    
    // Controls
    execute!(
        stdout,
        Print("\n"),
        SetForegroundColor(Color::DarkGrey),
        Print("  Controls: ↑/↓ Navigate | Enter: View | Q: Quit\n"),
        ResetColor
    )?;
    
    Ok(())
}

fn render_content_view(state: &NavigationState) -> io::Result<()> {
    let mut stdout = stdout();
    
    if let Some(expansion) = state.expansions.get(state.selected_index) {
        // Header
        execute!(
            stdout,
            SetForegroundColor(Color::Cyan),
            Print("╔═════════════════════════════════════════════════════════════════════════╗\n"),
            Print(format!("║ {:^71} ║\n", expansion.title)),
            Print("╚═════════════════════════════════════════════════════════════════════════╝\n"),
            ResetColor
        )?;
        
        execute!(
            stdout,
            SetForegroundColor(Color::Yellow),
            Print(format!("\n  Discipline: {}\n", expansion.discipline)),
            Print(format!("  Source: {}\n\n", expansion.source_url)),
            ResetColor
        )?;
        
        // Load and display content preview
        // Directory names match the original conversation filenames (with spaces as hyphens)
        let dir_name = match expansion.id {
            1 => "01-Questioning-AI-Consciousness",
            2 => "02-Converting-Game-Design-Document-to-Code",
            3 => "03-Scaling-Machine-to-3M-Revenue",
            4 => "04-Converting-Document-to-HTML5-Game",
            5 => "05-Interactive-Gamification-HTML-Interface",
            6 => "06-Remix-Minimalist-Rhyming-Clock",
            7 => "07-Growing-Up-Early-Internet",
            8 => "08-Overcoming-Self-Imposed-Limitations",
            9 => "09-Automated-Comic-Book-Synthesis",
            10 => "10-Personal-Assistant-Pricing",
            11 => "11-Doctoral-Level-Action-Plan",
            12 => "12-Tardis-Warp-Core-Design-Parallels",
            13 => "13-High-Performance-Linux-Machine",
            14 => "14-Narrative-Therapy-Fictional-Universe",
            15 => "15-Udon-Calculus-Functions-VRChat",
            16 => "16-Arcade-Button-GitHub-Codespaces",
            17 => "17-Procedural-Animation-Sailor-Moon",
            18 => "18-Creating-Digital-Artifact",
            19 => "19-Using-Real-Name-Self-Published",
            20 => "20-Developer-Groups-Token-Throughput",
            21 => "21-Art-as-Combinatorics-Code",
            _ => "unknown"
        };
        let content_path = format!("../expansions/{}/{}",
            dir_name,
            expansion.content_file
        );
        
        if let Ok(content) = fs::read_to_string(&content_path) {
            let lines: Vec<&str> = content.lines().take(30).collect();
            for line in lines {
                execute!(stdout, Print(format!("  {}\n", line)))?;
            }
            
            execute!(
                stdout,
                SetForegroundColor(Color::DarkGrey),
                Print("\n  [Content truncated for preview...]\n"),
                ResetColor
            )?;
        } else {
            execute!(
                stdout,
                SetForegroundColor(Color::Red),
                Print(format!("  Error: Could not load {}\n", content_path)),
                ResetColor
            )?;
        }
    }
    
    // Controls
    execute!(
        stdout,
        Print("\n"),
        SetForegroundColor(Color::DarkGrey),
        Print("  Controls: ESC/Backspace: Return | Q: Quit\n"),
        ResetColor
    )?;
    
    Ok(())
}

pub fn handle_input(state: &mut NavigationState, key: crossterm::event::KeyEvent) -> io::Result<bool> {
    match key.code {
        KeyCode::Char('q') | KeyCode::Char('Q') => {
            return Ok(false); // Exit
        }
        KeyCode::Up if !state.viewing_content => {
            if state.selected_index > 0 {
                state.selected_index -= 1;
            }
        }
        KeyCode::Down if !state.viewing_content => {
            if state.selected_index < state.expansions.len() - 1 {
                state.selected_index += 1;
            }
        }
        KeyCode::Enter if !state.viewing_content => {
            state.viewing_content = true;
        }
        KeyCode::Esc | KeyCode::Backspace if state.viewing_content => {
            state.viewing_content = false;
        }
        _ => {}
    }
    
    Ok(true) // Continue running
}
