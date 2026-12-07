# Page recipes

Paid traffic (default): header → hero (+ lead-form slot) → trust-bar → how-it-works → reviews → features → faq →
final-cta → footer → mobile-bar.

Short page (single offer): header → hero → trust-bar → reviews → faq → final-cta → footer → mobile-bar.

page.json:
```json
{
  "page": "spring-offer",
  "title": "…", "description": "…",
  "config": {"leadUrl": "/contact/"},
  "blocks": ["blocks/header/header-a", "blocks/hero/hero-a", "…"],
  "slots": {"lead-form": "blocks/lead-form/lead-form-a"}
}
```
`config` overrides brand.json `contact` for this page only.
