#!/usr/bin/env python3
"""
Setup script for GitHub Codespaces
Run this first!
"""
import subprocess
import os

print("🔧 Setting up Codespace for JIRA Classification...")

# Install Python dependencies
print("📦 Installing Python packages...")
subprocess.run(['pip', 'install', '-r', 'requirements.txt'], check=True)

print("✅ Setup complete!")
print("\n🎯 Next steps:")
print("1. Create a .env file with your JIRA credentials")
print("2. Run: python app.py")
print("\n💡 To create .env file, run:")
print("   touch .env")
print("   Then edit it with your JIRA details")