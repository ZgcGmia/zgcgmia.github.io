#!/usr/bin/env python3
"""
Convert futuresis-blog posts to ZGC-AGI talks format
"""

import os
import re
import shutil
import yaml
from pathlib import Path
from datetime import datetime
import frontmatter

def extract_summary(content, max_length=150):
    """Extract summary from markdown content"""
    # Remove markdown syntax for summary
    text = re.sub(r'[#*`\[\]()_]', '', content)
    text = re.sub(r'\n+', ' ', text)
    text = text.strip()
    
    if len(text) <= max_length:
        return text
    
    # Find the last complete sentence within max_length
    truncated = text[:max_length]
    last_period = truncated.rfind('。')
    if last_period > max_length * 0.7:  # If we find a period in the last 30%
        return text[:last_period + 1]
    else:
        return truncated + "..."

def generate_blog_url(post_path):
    """Generate the original blog URL"""
    post_name = post_path.name
    if post_name == "hello.md":
        return "https://blog.futuresis.com/posts/hello/"
    elif post_name == "index.md":
        parent_name = post_path.parent.name
        return f"https://blog.futuresis.com/posts/{parent_name}/"
    else:
        # For other cases, use the filename without extension
        name = post_name.replace('.md', '')
        return f"https://blog.futuresis.com/posts/{name}/"

def convert_blog_post(blog_post_path, talks_dir):
    """Convert a single blog post to talks format"""
    
    # Read the blog post
    with open(blog_post_path, 'r', encoding='utf-8') as f:
        post = frontmatter.load(f)
    
    # Extract metadata
    blog_meta = post.metadata
    content = post.content
    
    # Generate new metadata for talks format
    talks_meta = {
        'title': blog_meta.get('title', ''),
        'event': 'Blog Post',
        'event_url': generate_blog_url(blog_post_path),
        'location': 'Futuresis Blog',
        'summary': f"Blog post from Futuresis: {blog_meta.get('title', '')}",
        'abstract': extract_summary(content),
        'date': blog_meta.get('date', datetime.now().isoformat()),
        'all_day': True,
        'publishDate': datetime.now().isoformat(),
        'authors': [blog_meta.get('author', 'Futuresis Team')],
        'tags': blog_meta.get('tags', []) + ['Blog', 'Futuresis'],
        'blog_category': blog_meta.get('categories', []),
        'featured': False,
        'url_code': '',
        'url_pdf': '',
        'url_slides': '',
        'url_video': '',
        'slides': '',
        'projects': [],
        'original_blog_url': generate_blog_url(blog_post_path)
    }
    
    # Handle cover image
    cover_info = blog_meta.get('cover', {})
    if cover_info and cover_info.get('image'):
        talks_meta['image'] = {
            'filename': cover_info.get('image'),
            'caption': cover_info.get('caption', ''),
            'focal_point': 'Smart',
            'preview_only': False
        }
    
    # Create talks directory
    if blog_post_path.name == "hello.md":
        talks_post_dir = talks_dir / "futuresis-hello"
    elif blog_post_path.name == "index.md":
        parent_name = blog_post_path.parent.name
        talks_post_dir = talks_dir / f"futuresis-{parent_name}"
    else:
        name = blog_post_path.stem
        talks_post_dir = talks_dir / f"futuresis-{name}"
    
    talks_post_dir.mkdir(exist_ok=True)
    
    # Copy all images from the blog post directory
    if blog_post_path.name == "index.md":
        # For bundle posts, copy all images from the same directory
        source_dir = blog_post_path.parent
        image_extensions = ['.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg', '.JPG', '.PNG', '.JPEG', '.GIF', '.WEBP', '.SVG', '.HEIC']

        for file_path in source_dir.iterdir():
            if file_path.is_file() and file_path.suffix in image_extensions:
                dest_path = talks_post_dir / file_path.name
                shutil.copy2(file_path, dest_path)
                print(f"Copied image: {file_path} -> {dest_path}")
                
                # If this is the cover image, also create a featured version for Wowchemy
                if cover_info and cover_info.get('image') and file_path.name == cover_info['image']:
                    featured_path = talks_post_dir / f"featured{file_path.suffix}"
                    shutil.copy2(file_path, featured_path)
                    print(f"Created featured image: {file_path} -> {featured_path}")
    else:
        # For single file posts, only copy cover image if specified
        if cover_info and cover_info.get('image'):
            cover_image_name = cover_info['image']
            cover_source = blog_post_path.parent / cover_image_name

            if cover_source.exists():
                cover_dest = talks_post_dir / cover_image_name
                shutil.copy2(cover_source, cover_dest)
                print(f"Copied cover image: {cover_source} -> {cover_dest}")
                
                # Also create a featured version for Wowchemy
                featured_path = talks_post_dir / f"featured{Path(cover_image_name).suffix}"
                shutil.copy2(cover_source, featured_path)
                print(f"Created featured image: {cover_source} -> {featured_path}")
    
    # Create the talks post content with full blog content
    talks_content = f"""---
{yaml.dump(talks_meta, default_flow_style=False, allow_unicode=True)}---

{content}
"""
    
    # Write the talks post
    talks_post_file = talks_post_dir / "index.md"
    with open(talks_post_file, 'w', encoding='utf-8') as f:
        f.write(talks_content)
    
    print(f"Converted: {blog_post_path} -> {talks_post_file}")
    return talks_post_file

def main():
    """Main conversion function"""
    # Define paths
    blog_dir = Path("futuresis-blog/content/post")
    talks_dir = Path("content/talks")
    
    if not blog_dir.exists():
        print(f"Error: Blog directory {blog_dir} does not exist")
        return
    
    # Create talks directory if it doesn't exist
    talks_dir.mkdir(exist_ok=True)
    
    # Find all blog posts
    blog_posts = []
    
    # Handle single file posts
    for md_file in blog_dir.glob("*.md"):
        blog_posts.append(md_file)
    
    # Handle bundle posts (directories with index.md)
    for post_dir in blog_dir.iterdir():
        if post_dir.is_dir():
            index_file = post_dir / "index.md"
            if index_file.exists():
                blog_posts.append(index_file)
    
    print(f"Found {len(blog_posts)} blog posts to convert")
    
    # Convert each blog post
    converted_count = 0
    for blog_post in blog_posts:
        try:
            convert_blog_post(blog_post, talks_dir)
            converted_count += 1
        except Exception as e:
            print(f"Error converting {blog_post}: {e}")
    
    print(f"\nConversion complete: {converted_count}/{len(blog_posts)} posts converted successfully")

if __name__ == "__main__":
    main()
