# ZGC AGI Website

This is the official website for the ZGC AGI research group.

## GitHub Pages Deployment

This website is automatically deployed to GitHub Pages using GitHub Actions. The site is available at:
https://ctrl-alt-wang.github.io/ZGC-AGI-Website/

### Automatic Deployment

Every push to the `main` branch triggers an automatic deployment to GitHub Pages. The deployment process:

1. Builds the Hugo site using the latest Hugo extended version
2. Generates static files in the `public` directory
3. Deploys the site to GitHub Pages

### Manual Deployment

You can also trigger a manual deployment by going to the Actions tab in the GitHub repository and running the "Deploy Hugo site to Pages" workflow.

### Local Development

To run the site locally:

```bash
hugo server -D
```

The site will be available at `http://localhost:1313/ZGC-AGI-Website/`

## Built with

- [Hugo](https://gohugo.io/) - Static site generator
- [Wowchemy](https://wowchemy.com/) - Hugo theme for academic websites