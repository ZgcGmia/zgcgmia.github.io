# Blog Integration Scripts

This directory contains scripts to integrate Futuresis blog content into the ZGC-AGI website's talks section.

## Overview

The integration allows blog posts from `futuresis-blog/content/post/` to be displayed in the ZGC-AGI website's talks page, with proper formatting and external links to the original blog.

## Files

- `convert_blog_to_talks.py` - Main conversion script
- `update_blog_content.py` - Update script that removes old content and re-converts
- `requirements.txt` - Python dependencies
- `README.md` - This documentation

## Setup

1. Install Python dependencies:
   ```bash
   pip install -r scripts/requirements.txt
   ```

## Usage

### Initial Conversion
To convert blog posts for the first time:
```bash
python scripts/convert_blog_to_talks.py
```

### Update Existing Content
To update blog content (removes old and re-converts):
```bash
python scripts/update_blog_content.py
```

## How It Works

### 1. Content Conversion
- Reads blog posts from `futuresis-blog/content/post/`
- Converts front matter from blog format to talks/event format
- Generates external links to the original blog posts
- Creates summary from blog content

### 2. Image Handling
- Copies all images from blog post directories
- Maintains original file names and structure
- Supports various image formats (PNG, JPG, JPEG, GIF, WEBP, SVG, HEIC)

### 3. Template Integration
- Uses custom `layouts/section/talks.html` template
- Separates blog posts from regular talks
- Groups blog posts by category
- Provides enhanced styling for blog content

## Front Matter Mapping

| Blog Field | Talks Field | Notes |
|------------|-------------|-------|
| `title` | `title` | Direct mapping |
| `date` | `date` | Direct mapping |
| `author` | `authors` | Converted to array |
| `tags` | `tags` | Extended with "Blog", "Futuresis" |
| `categories` | `blog_category` | Preserved for grouping |
| `cover.image` | `image` | Image metadata |
| - | `event` | Set to "Blog Post" |
| - | `event_url` | Generated blog URL |
| - | `external_link` | Points to original blog |

## Generated Content Structure

```
content/talks/
├── _index.md                    # Updated talks index
├── futuresis-hello/             # Blog post: hello.md
│   └── index.md
├── futuresis-2025-Manus/        # Blog post: 2025-Manus
│   ├── index.md
│   ├── cover.png
│   ├── image2.png
│   └── ...
└── ...
```

## Template Features

The custom talks template (`layouts/section/talks.html`) provides:

- **Separation**: Blog posts and regular talks are displayed separately
- **Categorization**: Blog posts are grouped by category (Research, Product, Team, etc.)
- **Enhanced Display**: Special styling for blog posts with cover images
- **External Links**: Clear indication and links to original blog posts
- **Responsive Design**: Mobile-friendly layout

## Maintenance

### Adding New Blog Posts
1. Add new posts to `futuresis-blog/content/post/`
2. Run `python scripts/update_blog_content.py`
3. Test with `hugo server`

### Updating Existing Posts
1. Modify posts in `futuresis-blog/content/post/`
2. Run `python scripts/update_blog_content.py`
3. Test with `hugo server`

### Customizing Display
- Modify `layouts/section/talks.html` for layout changes
- Update `content/talks/_index.md` for page description
- Adjust CSS in the template for styling changes

## Troubleshooting

### Images Not Displaying
- Check if images were copied to talks directories
- Verify image file extensions are supported
- Ensure image paths in blog posts are relative

### Blog Posts Not Showing
- Verify blog posts have proper front matter
- Check if conversion script ran without errors
- Ensure talks template is being used

### External Links Not Working
- Check URL generation in `convert_blog_to_talks.py`
- Verify blog post directory structure
- Test generated URLs manually

## Future Enhancements

Potential improvements:
- Automatic synchronization with blog updates
- Better image optimization
- Category-based filtering
- Search functionality
- RSS feed integration
