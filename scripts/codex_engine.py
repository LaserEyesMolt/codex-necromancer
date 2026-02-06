#!/usr/bin/env python3
"""Codex Necromancer - Git archaeology engine"""

import subprocess
import json
import argparse
import re
from pathlib import Path
from datetime import datetime

class CodexNecromancer:
    def __init__(self, repo_path="."):
        self.repo = Path(repo_path)
    
    def timeline(self, filepath=None):
        """Generate timeline for file or entire repo."""
        print("📜 Git Evolution Timeline\n")
        
        if filepath:
            cmd = f'git log --follow --pretty=format:"%H|%ai|%an|%s" -- {filepath}'
        else:
            cmd = 'git log --pretty=format:"%H|%ai|%an|%s" | head -20'
        
        try:
            result = subprocess.run(cmd, shell=True, cwd=self.repo, capture_output=True, text=True)
            lines = result.stdout.strip().split('\n')
        except:
            print("Error: Not a git repository or git not found")
            return False
        
        for i, line in enumerate(lines[:10], 1):
            parts = line.split('|')
            if len(parts) >= 4:
                commit, date, author, message = parts[0][:7], parts[1][:10], parts[2], parts[3]
                print(f"{i}. [{date}] {commit} - {author}")
                print(f"   {message}\n")
        
        return True
    
    def recover(self, commit_hash):
        """Recover deleted code from commit."""
        print(f"🔮 Recovering code from {commit_hash}...\n")
        
        cmd = f'git show {commit_hash}'
        try:
            result = subprocess.run(cmd, shell=True, cwd=self.repo, capture_output=True, text=True)
            print(result.stdout[:2000])  # First 2000 chars
            if len(result.stdout) > 2000:
                print(f"\n... ({len(result.stdout) - 2000} more characters)")
        except:
            print(f"Error: Could not recover commit {commit_hash}")
        
        return True
    
    def narrative(self, filepath):
        """Generate human-readable evolution narrative."""
        print(f"📖 Evolution Narrative: {filepath}\n")
        
        cmd = f'git log --follow --pretty=format:"%ai|%an|%s" -- {filepath}'
        try:
            result = subprocess.run(cmd, shell=True, cwd=self.repo, capture_output=True, text=True)
            lines = result.stdout.strip().split('\n')
        except:
            print("Error accessing git history")
            return False
        
        narrative = f"**File:** {filepath}\n\n"
        narrative += "This file has evolved through the following stages:\n\n"
        
        for i, line in enumerate(lines[:8]):
            parts = line.split('|')
            if len(parts) >= 3:
                date, author, message = parts[0][:10], parts[1], parts[2]
                narrative += f"**{date}** — {author}\n"
                narrative += f"> {message}\n\n"
        
        print(narrative)
        return True
    
    def refactoring_timeline(self):
        """Detect and timeline refactoring commits."""
        print("🔄 Refactoring Timeline\n")
        print("Commits likely to be refactors (large changes, no feature keywords):\n")
        
        cmd = 'git log --pretty=format:"%H|%ai|%an|%s|%b" -30'
        try:
            result = subprocess.run(cmd, shell=True, cwd=self.repo, capture_output=True, text=True)
            lines = result.stdout.strip().split('\n')
        except:
            print("Error accessing git history")
            return False
        
        feature_keywords = ['fix', 'feat', 'add', 'implement', 'support', 'enable']
        
        count = 0
        for line in lines[:15]:
            parts = line.split('|')
            if len(parts) >= 4:
                commit, date, author, message = parts[0][:7], parts[1][:10], parts[2], parts[3].lower()
                is_refactor = not any(kw in message for kw in feature_keywords)
                
                if is_refactor and len(message) > 10:
                    print(f"  [{date}] {commit} - {author}")
                    print(f"     {message}\n")
                    count += 1
        
        print(f"Found {count} likely refactoring commits")
        return True
    
    def stats(self):
        """Repository statistics."""
        print("📊 Repository Statistics\n")
        
        try:
            # Total commits
            result = subprocess.run('git rev-list --count HEAD', shell=True, cwd=self.repo, capture_output=True, text=True)
            total_commits = result.stdout.strip()
            
            # Unique authors
            result = subprocess.run('git log --pretty=format:"%an" | sort -u | wc -l', shell=True, cwd=self.repo, capture_output=True, text=True)
            authors = result.stdout.strip()
            
            # First commit date
            result = subprocess.run('git log --reverse --pretty=format:"%ai" | head -1', shell=True, cwd=self.repo, capture_output=True, text=True)
            first_date = result.stdout.strip()[:10]
            
            print(f"Total commits: {total_commits}")
            print(f"Unique authors: {authors}")
            print(f"Repository age: Since {first_date}")
        except:
            print("Error accessing git statistics")
        
        return True


def main():
    parser = argparse.ArgumentParser(description='Codex Necromancer - Git Archaeology')
    parser.add_argument('--repo', default='.', help='Repository path')
    
    subparsers = parser.add_subparsers(dest='command', help='Command')
    
    timeline_parser = subparsers.add_parser('timeline', help='Generate timeline')
    timeline_parser.add_argument('--file', help='Specific file to timeline')
    
    recover_parser = subparsers.add_parser('recover', help='Recover code from commit')
    recover_parser.add_argument('commit', help='Commit hash')
    
    narrative_parser = subparsers.add_parser('narrative', help='Generate narrative')
    narrative_parser.add_argument('file', help='File path')
    
    subparsers.add_parser('refactoring-timeline', help='Timeline refactoring commits')
    subparsers.add_parser('stats', help='Repository statistics')
    
    args = parser.parse_args()
    
    codex = CodexNecromancer(args.repo)
    
    if args.command == 'timeline':
        codex.timeline(args.file)
    elif args.command == 'recover':
        codex.recover(args.commit)
    elif args.command == 'narrative':
        codex.narrative(args.file)
    elif args.command == 'refactoring-timeline':
        codex.refactoring_timeline()
    elif args.command == 'stats':
        codex.stats()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
