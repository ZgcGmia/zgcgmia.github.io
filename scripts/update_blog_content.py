#!/usr/bin/env python3
"""
Update blog content in talks section
This script removes existing blog posts and re-converts them from futuresis-blog
"""

import shutil
from pathlib import Path
import subprocess
import sys

def remove_existing_blog_posts():
    """Remove existing blog posts from talks directory"""
    talks_dir = Path("content/talks")
    
    if not talks_dir.exists():
        print("Talks directory does not exist")
        return
    
    # Find and remove directories that start with "futuresis-"
    removed_count = 0
    for item in talks_dir.iterdir():
        if item.is_dir() and item.name.startswith("futuresis-"):
            print(f"Removing existing blog post: {item}")
            shutil.rmtree(item)
            removed_count += 1
    
    print(f"Removed {removed_count} existing blog posts")

def run_conversion():
    """Run the blog conversion script"""
    print("Running blog conversion script...")
    try:
        result = subprocess.run([sys.executable, "scripts/convert_blog_to_talks.py"], 
                              capture_output=True, text=True, check=True)
        print(result.stdout)
        if result.stderr:
            print("Warnings/Errors:", result.stderr)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error running conversion script: {e}")
        print("STDOUT:", e.stdout)
        print("STDERR:", e.stderr)
        return False

def main():
    """Main update function"""
    print("=== Updating Blog Content in Talks Section ===")
    
    # Step 1: Remove existing blog posts
    print("\n1. Removing existing blog posts...")
    remove_existing_blog_posts()
    
    # Step 2: Re-convert blog posts
    print("\n2. Converting blog posts...")
    success = run_conversion()
    
    if success:
        print("\n✅ Blog content update completed successfully!")
        print("\nNext steps:")
        print("1. Review the updated talks page")
        print("2. Test the website with: hugo server")
        print("3. Build for production with: hugo --minify")
    else:
        print("\n❌ Blog content update failed!")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
