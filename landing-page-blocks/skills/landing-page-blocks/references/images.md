# Images

Code never contains real images: each image is `{{img:<slot>}}`. `tools/build.py` fills a slot from block.json:
`example_repo` (file in the project) → `example_source` if it is a URL → a grey labelled placeholder.
The `brand-logo` slot is filled from brand.json `logo.file`.

Slot naming: `<block-id>-<role>` (`hero-b-main`), or a shared name reused across blocks (`logo-1`, `product-x`).

| Field | Example |
| --- | --- |
| slot | hero-a-main |
| ratio | 16:9 |
| min_size | 1200×675 |
| format | WebP or JPG, < 150 KB |
| subject | Real customers using the product, faces visible, natural light |
| alt | Two customers reviewing their plan on a laptop |
| example_repo | examples/hero-team.webp |
| example_source | ~~image library path or URL |

Add examples to the project only as compressed WebP (max 1200 px wide, quality ~72).
Only use images and logos the user has the right to use. No photos of public figures.
