# data-cleaning-site

Public site for a done-for-you data-cleaning service: the blog content and a
style gallery that renders every post under switchable themes.

`build_gallery.py` reads the Markdown posts in `blog/` and generates a
self-contained `site/gallery.html`. A GitHub Actions workflow builds it and
deploys it to GitHub Pages on every push to `main`.

Build locally:

```bash
pip install -r requirements.txt
python build_gallery.py
open site/gallery.html
```

> Strategy, plans, and internal docs live in a separate private repository. This
> repo contains only the public-facing content and the site builder.
