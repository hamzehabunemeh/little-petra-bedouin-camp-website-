# Little Petra Bedouin Camp website

Static, multi-page website (English + Arabic) for Little Petra Bedouin Camp, built for GitHub Pages.

- English pages live at the root (`index.html`, `tents.html`, …); Arabic (RTL) pages live in `ar/`.
- All copy is in `tools/build.py`. Edit it, then run `python3 tools/build.py` to regenerate every page.
- Photos: `assets/img/` (WebP at 800 px and 1600 px, plus a JPEG fallback). `tools/images.py` rebuilds them from the source photos.
- Motion: GSAP + ScrollTrigger + SplitText and Lenis smooth scrolling, vendored in `assets/vendor/`. Everything respects `prefers-reduced-motion`.
- Booking form posts to FormSubmit (`reservations@littlepetracamp.com`). The inbox owner must click the one-time activation email that FormSubmit sends after the first submission.
- Brand assets: `brand/`.

**Demo mode:** every page has `noindex, nofollow` and `robots.txt` blocks all crawlers. Remove both when the camp approves the site.
