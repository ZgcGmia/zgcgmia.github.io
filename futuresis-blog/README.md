# Futuresis Blog Project

This is a Hugo-based blog project. Hugo is a fast and modern static site generator written in Go.

## Prerequisites

Before you begin, ensure you have the following installed:
- [Hugo](https://gohugo.io/installation/)
- [Git](https://git-scm.com/downloads)

## Getting Started

1. Clone the repository:
```bash
git clone https://github.com/volltin/futuresis-blog.git
cd futuresis-blog
```

2. Install theme dependencies:
```bash
git submodule update --init --recursive
```

## Development

### Starting the Development Server

To start the development server with live reload:
```bash
hugo server -D
```

The site will be available at `http://localhost:1313/` ((Please refer to the console output.)

### Creating New Content

1. Create a new post:
```bash
hugo new content post/your-post-name.md
```

2. For posts with static resources (e.g., images):
   - Create a folder named after your post (e.g., `content/post/your-post-name/`)
   - Move the Markdown file into this folder and rename it to `index.md`
   - Place all static resources (images, etc.) in the same folder
   - Reference the resources in your Markdown using relative paths

For example:
```
content/
  post/
    your-post-name/
      index.md
      image1.jpg
      image2.png
```

3. Edit the created files in `content/posts/`

### Writing Content

Posts are written in Markdown format. Each post should have front matter at the top:

```yaml
---
title: "Your Post Title"
date: 2024-04-26
draft: true
tags: ["tag1", "tag2"]
categories: ["category"]
---
```

### Building the Site

To build the site for production:
```bash
hugo
```

The generated site will be in the `public/` directory.

## Deployment

The `public/` directory contains the static files ready for deployment. You can deploy these files to any static hosting service like:
- GitHub Pages
- Netlify
- Vercel
- AWS S3

## Contributing

1. Create a new branch for your changes
2. Make your changes
3. Submit a pull request
