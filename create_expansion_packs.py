#!/usr/bin/env python3
"""
Script to create expansion pack structure for all conversation files.
Creates content.md and manifest.json for each conversation.
"""

import os
import json
import re
from pathlib import Path

# Base paths
CONVERSATIONS_DIR = Path("/workspaces/Combine-2/conversations")
EXPANSIONS_DIR = Path("/workspaces/Combine-2/expansions")

# Conversation mappings (id, filename, title extracted from files)
conversations = [
    {"id": 1, "filename": "01-Questioning-AI-Consciousness.md", "title": "Philosophical Inquiry into AI Consciousness and Sentience Potential", "discipline": "Philosophy of Mind, Artificial Intelligence, Cognitive Science", "topic": "Phenomenology of artificial consciousness, energy-consciousness correlations, and sentience benchmarking"},
    {"id": 2, "filename": "02-Converting-Game-Design-Document-to-Code.md", "title": "Systematic Translation of Game Design Documentation into Executable Code Architecture", "discipline": "Software Engineering, Game Design, Systems Architecture", "topic": "Game development methodology, document-to-implementation pipelines, rapid prototyping strategies"},
    {"id": 3, "filename": "03-Scaling-Machine-to-3M-Revenue.md", "title": "Scaling a Machine to $3M Annual Revenue", "discipline": "", "topic": "Scaling a machine to $3M annual revenue"},
    {"id": 4, "filename": "04-Converting-Document-to-HTML5-Game.md", "title": "Converting Document to HTML5 Game", "discipline": "", "topic": "Converting document to HTML5 game"},
    {"id": 5, "filename": "05-Interactive-Gamification-HTML-Interface.md", "title": "Interactive Gamification HTML Interface", "discipline": "", "topic": "Interactive gamification HTML interface"},
    {"id": 6, "filename": "06-Remix-Minimalist-Rhyming-Clock.md", "title": "Remix of Minimalist Rhyming Clock", "discipline": "", "topic": "Remix of Minimalist Rhyming Clock"},
    {"id": 7, "filename": "07-Growing-Up-Early-Internet.md", "title": "Growing Up with Early Internet and Personal Computers", "discipline": "", "topic": "Growing up with early internet and personal computers"},
    {"id": 8, "filename": "08-Overcoming-Self-Imposed-Limitations.md", "title": "Overcoming Self-Imposed Limitations", "discipline": "", "topic": "Overcoming self-imposed limitations"},
    {"id": 9, "filename": "09-Automated-Comic-Book-Synthesis.md", "title": "Automated Comic Book Synthesis Platform", "discipline": "", "topic": "Automated comic book synthesis platform"},
    {"id": 10, "filename": "10-Personal-Assistant-Pricing.md", "title": "Personal Assistant Pricing", "discipline": "", "topic": "Personal assistant pricing"},
    {"id": 11, "filename": "11-Doctoral-Level-Action-Plan.md", "title": "Doctoral-Level Action Plan Development", "discipline": "", "topic": "Doctoral-level action plan development"},
    {"id": 12, "filename": "12-Tardis-Warp-Core-Design-Parallels.md", "title": "Tardis and Warp Core Design Parallels", "discipline": "", "topic": "Tardis and Warp Core design parallels"},
    {"id": 13, "filename": "13-High-Performance-Linux-Machine.md", "title": "High-Performance Linux Machine Configuration", "discipline": "", "topic": "High-performance Linux machine configuration"},
    {"id": 14, "filename": "14-Narrative-Therapy-Fictional-Universe.md", "title": "Narrative Therapy and Fictional Universe Building", "discipline": "", "topic": "Narrative therapy and fictional universe building"},
    {"id": 15, "filename": "15-Udon-Calculus-Functions-VRChat.md", "title": "Udon Calculus Functions for VRChat", "discipline": "", "topic": "Udon calculus functions for VRChat"},
    {"id": 16, "filename": "16-Arcade-Button-GitHub-Codespaces.md", "title": "Arcade Button for Automated GitHub Codespaces Push", "discipline": "", "topic": "Arcade button for automated GitHub Codespaces push"},
    {"id": 17, "filename": "17-Procedural-Animation-Sailor-Moon.md", "title": "Procedural Animation and Infinite Sailor Moon Episodes", "discipline": "", "topic": "Procedural animation and infinite Sailor Moon episodes"},
    {"id": 18, "filename": "18-Creating-Digital-Artifact.md", "title": "Creating a Digital Artifact from Document", "discipline": "", "topic": "Creating a digital artifact from document"},
    {"id": 19, "filename": "19-Using-Real-Name-Self-Published.md", "title": "Using Your Real Name for Self-Published Work", "discipline": "", "topic": "Using your real name for self-published work"},
    {"id": 20, "filename": "20-Developer-Groups-Token-Throughput.md", "title": "Developer Groups and Token Throughput Optimization", "discipline": "", "topic": "Developer groups and token throughput optimization"},
    {"id": 21, "filename": "21-Art-as-Combinatorics-Code.md", "title": "Art as Combinatorics and Code", "discipline": "", "topic": "Art as combinatorics and code"}
]

def extract_source_url(content):
    """Extract source URL from markdown content"""
    match = re.search(r'\*\*Source:\*\*\s+(https?://[^\s]+)', content)
    return match.group(1) if match else ""

def create_expansion_pack(conv):
    """Create expansion pack for a single conversation"""
    conv_file = CONVERSATIONS_DIR / conv["filename"]
    expansion_dir = EXPANSIONS_DIR / conv["filename"].replace(".md", "")
    
    # Create expansion directory if it doesn't exist
    expansion_dir.mkdir(parents=True, exist_ok=True)
    
    # Read original content
    try:
        with open(conv_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ Error reading {conv['filename']}: {e}")
        return False
    
    # Extract source URL
    source_url = extract_source_url(content)
    
    # Create content.md (copy of original)
    content_file = expansion_dir / "content.md"
    try:
        with open(content_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ Created {content_file}")
    except Exception as e:
        print(f"❌ Error creating content.md for {conv['filename']}: {e}")
        return False
    
    # Create manifest.json
    manifest = {
        "id": conv["id"],
        "title": conv["title"],
        "discipline": conv["discipline"],
        "description": conv["topic"],
        "content_file": "content.md",
        "source_url": source_url
    }
    
    manifest_file = expansion_dir / "manifest.json"
    try:
        with open(manifest_file, 'w', encoding='utf-8') as f:
            json.dump(manifest, f, indent=2)
        print(f"✅ Created {manifest_file}")
    except Exception as e:
        print(f"❌ Error creating manifest.json for {conv['filename']}: {e}")
        return False
    
    return True

def main():
    """Process all conversations"""
    print("=" * 60)
    print("Creating Expansion Packs for All Conversations")
    print("=" * 60)
    print()
    
    success_count = 0
    total = len(conversations)
    
    for conv in conversations:
        print(f"\nProcessing: {conv['filename']}")
        print("-" * 60)
        if create_expansion_pack(conv):
            success_count += 1
        print()
    
    print("=" * 60)
    print(f"COMPLETION SUMMARY")
    print("=" * 60)
    print(f"✅ Successfully processed: {success_count}/{total}")
    if success_count < total:
        print(f"❌ Failed: {total - success_count}/{total}")
    print()

if __name__ == "__main__":
    main()
