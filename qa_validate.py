#!/usr/bin/env python3
"""
QA Validation Script for Combine Research GDevelop Extension
Validates structure, syntax, and completeness
"""

import json
import os
import sys
from pathlib import Path

class QAValidator:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.passed = []
        
    def log_pass(self, test_name):
        self.passed.append(f"✓ {test_name}")
        
    def log_error(self, test_name, message):
        self.errors.append(f"✗ {test_name}: {message}")
        
    def log_warning(self, test_name, message):
        self.warnings.append(f"⚠ {test_name}: {message}")
    
    def validate_json_file(self, filepath, test_name):
        """Validate JSON syntax"""
        try:
            with open(filepath, 'r') as f:
                json.load(f)
            self.log_pass(f"{test_name} - Valid JSON")
            return True
        except json.JSONDecodeError as e:
            self.log_error(test_name, f"Invalid JSON: {e}")
            return False
        except FileNotFoundError:
            self.log_error(test_name, f"File not found: {filepath}")
            return False
    
    def validate_gdevelop_extension(self):
        """Validate GDevelop extension structure"""
        extension_path = Path("gdevelop-extension")
        
        # Check directory exists
        if not extension_path.exists():
            self.log_error("Extension Directory", "gdevelop-extension/ not found")
            return
        
        # Check required files
        required_files = [
            "extension.json",
            "combineresearchtools.js",
            "README.md"
        ]
        
        for filename in required_files:
            filepath = extension_path / filename
            if filepath.exists():
                self.log_pass(f"Required file: {filename}")
            else:
                self.log_error(f"Required file: {filename}", "File not found")
        
        # Validate extension.json
        extension_json_path = extension_path / "extension.json"
        if self.validate_json_file(extension_json_path, "extension.json syntax"):
            # Check required fields
            with open(extension_json_path, 'r') as f:
                data = json.load(f)
                required_fields = [
                    "name", "fullName", "version", "description",
                    "extensionNamespace", "eventsBasedBehaviors", "eventsFunctions"
                ]
                for field in required_fields:
                    if field in data:
                        self.log_pass(f"extension.json field: {field}")
                    else:
                        self.log_error(f"extension.json field: {field}", "Missing field")
                
                # Check behaviors
                if "eventsBasedBehaviors" in data:
                    behaviors = data["eventsBasedBehaviors"]
                    if len(behaviors) > 0:
                        self.log_pass(f"Behaviors defined: {len(behaviors)}")
                    else:
                        self.log_warning("Behaviors", "No behaviors defined")
                
                # Check functions
                if "eventsFunctions" in data:
                    functions = data["eventsFunctions"]
                    if len(functions) > 0:
                        self.log_pass(f"Global functions defined: {len(functions)}")
                    else:
                        self.log_warning("Functions", "No global functions defined")
        
        # Check examples directory
        examples_path = extension_path / "examples"
        if examples_path.exists() and examples_path.is_dir():
            self.log_pass("Examples directory exists")
            example_files = list(examples_path.glob("*.json"))
            self.log_pass(f"Example files: {len(example_files)}")
            
            for example_file in example_files:
                self.validate_json_file(example_file, f"Example: {example_file.name}")
        else:
            self.log_warning("Examples", "No examples directory found")
    
    def validate_expansion_packs(self):
        """Validate expansion pack structure"""
        expansions_path = Path("expansions")
        
        if not expansions_path.exists():
            self.log_error("Expansion Packs", "expansions/ directory not found")
            return
        
        expansion_dirs = [d for d in expansions_path.iterdir() if d.is_dir()]
        expected_count = 21
        
        if len(expansion_dirs) == expected_count:
            self.log_pass(f"Expansion pack count: {len(expansion_dirs)}/{expected_count}")
        else:
            self.log_warning("Expansion pack count", 
                           f"Found {len(expansion_dirs)}, expected {expected_count}")
        
        # Validate each expansion pack
        valid_packs = 0
        for expansion_dir in expansion_dirs:
            manifest_path = expansion_dir / "manifest.json"
            content_path = expansion_dir / "content.md"
            
            has_manifest = manifest_path.exists()
            has_content = content_path.exists()
            
            if has_manifest and has_content:
                valid_packs += 1
                # Validate manifest JSON
                if self.validate_json_file(manifest_path, 
                                         f"Manifest: {expansion_dir.name}"):
                    with open(manifest_path, 'r') as f:
                        manifest = json.load(f)
                        required_fields = ["id", "title", "discipline", "description"]
                        missing = [f for f in required_fields if f not in manifest]
                        if not missing:
                            self.log_pass(f"Pack structure: {expansion_dir.name}")
                        else:
                            self.log_error(f"Pack structure: {expansion_dir.name}",
                                         f"Missing fields: {missing}")
            else:
                missing = []
                if not has_manifest:
                    missing.append("manifest.json")
                if not has_content:
                    missing.append("content.md")
                self.log_error(f"Pack structure: {expansion_dir.name}",
                             f"Missing: {', '.join(missing)}")
        
        self.log_pass(f"Valid expansion packs: {valid_packs}/{len(expansion_dirs)}")
    
    def validate_documentation(self):
        """Validate documentation files"""
        docs = [
            ("README.md", "Main README"),
            ("ARCHITECTURE.md", "Architecture documentation"),
            ("GDEVELOP_QUICKSTART.md", "GDevelop quickstart"),
            ("gdevelop-extension/README.md", "Extension README")
        ]
        
        for filepath, name in docs:
            path = Path(filepath)
            if path.exists():
                size = path.stat().st_size
                if size > 100:  # At least 100 bytes
                    self.log_pass(f"Documentation: {name} ({size} bytes)")
                else:
                    self.log_warning(f"Documentation: {name}", "File is very small")
            else:
                self.log_error(f"Documentation: {name}", "File not found")
    
    def validate_scripts(self):
        """Validate packaging scripts"""
        scripts = [
            "package-gdevelop-extension.sh",
            "create_expansion_packs.py"
        ]
        
        for script in scripts:
            path = Path(script)
            if path.exists():
                # Check if executable (on Unix-like systems)
                if os.access(path, os.X_OK):
                    self.log_pass(f"Script: {script} (executable)")
                else:
                    self.log_warning(f"Script: {script}", "Not executable")
            else:
                self.log_error(f"Script: {script}", "File not found")
    
    def validate_rust_project(self):
        """Validate Rust terminal application"""
        rust_path = Path("central_index")
        
        if rust_path.exists():
            cargo_toml = rust_path / "Cargo.toml"
            src_dir = rust_path / "src"
            
            if cargo_toml.exists():
                self.log_pass("Rust: Cargo.toml found")
            else:
                self.log_error("Rust: Cargo.toml", "File not found")
            
            if src_dir.exists() and src_dir.is_dir():
                src_files = list(src_dir.glob("*.rs"))
                self.log_pass(f"Rust: {len(src_files)} source files")
            else:
                self.log_error("Rust: src/", "Directory not found")
        else:
            self.log_warning("Rust project", "central_index/ not found")
    
    def run_all_tests(self):
        """Run all QA tests"""
        print("=" * 70)
        print("QA VALIDATION REPORT - Combine Research GDevelop Extension")
        print("=" * 70)
        print()
        
        print("Running validation tests...\n")
        
        self.validate_gdevelop_extension()
        self.validate_expansion_packs()
        self.validate_documentation()
        self.validate_scripts()
        self.validate_rust_project()
        
        print("\n" + "=" * 70)
        print("RESULTS")
        print("=" * 70)
        
        # Print passed tests
        if self.passed:
            print(f"\n✓ PASSED ({len(self.passed)} tests):")
            for item in self.passed:
                print(f"  {item}")
        
        # Print warnings
        if self.warnings:
            print(f"\n⚠ WARNINGS ({len(self.warnings)}):")
            for item in self.warnings:
                print(f"  {item}")
        
        # Print errors
        if self.errors:
            print(f"\n✗ ERRORS ({len(self.errors)}):")
            for item in self.errors:
                print(f"  {item}")
        
        # Summary
        print("\n" + "=" * 70)
        print("SUMMARY")
        print("=" * 70)
        print(f"  Passed:   {len(self.passed)}")
        print(f"  Warnings: {len(self.warnings)}")
        print(f"  Errors:   {len(self.errors)}")
        
        if self.errors:
            print("\n❌ QA FAILED - Please fix errors above")
            return False
        elif self.warnings:
            print("\n⚠️  QA PASSED WITH WARNINGS")
            return True
        else:
            print("\n✅ QA PASSED - All checks successful!")
            return True

if __name__ == "__main__":
    validator = QAValidator()
    success = validator.run_all_tests()
    sys.exit(0 if success else 1)
