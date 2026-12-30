# Google Shopping and OpenAI product feed test samples

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

Synthetic product feed files for testing feed validation, plus two image files that demonstrate why pixel dimensions must be decoded from the file rather than inferred from a filename.

Maintained alongside [FeedCheck](https://feedcheck.pro) — a browser-local product feed checker. All data here is synthetic. No merchant catalog, customer record, or live product URL is included.

## What is in this repository

| File | What it is | Expected result |
| --- | --- | --- |
| `google-shopping-valid.xml` | One-product Google Shopping RSS 2.0 feed, Google `g:` namespace, no deliberate defects | 1 product, 0 errors |
| `google-shopping-errors.xml` | 15-product Shopify-style feed with deliberate price, availability and duplicate-ID defects | 15 products; 6 rows with findings (12 error findings) |
| `openai-stable-9-fields-valid.jsonl` | One row with the ten required OpenAI Stable discovery fields populated (the filename is historical) | 1 product, 0 errors under ruleset 1.3.0 |
| `openai-stable-9-fields-invalid.jsonl` | One row with missing required fields, an invalid URL, an invalid availability value and an invalid price | 1 product, 10 errors under ruleset 1.3.0 |
| `images/google-shopping-500x500-pass.png` | Synthetic 500×500 PNG | Meets the 2027-01-31 minimum |
| `images/google-shopping-499x500-fail.png` | Synthetic 499×500 PNG | One pixel under the minimum on the width |
| `scripts/make_sample_images.py` | Deterministic generator for the two PNGs (Python standard library only) | Regenerates both images byte-for-byte |

## Google Shopping samples

`google-shopping-valid.xml` is a minimal RSS 2.0 product feed with the Google namespace declared:

```xml
<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0">
```

`google-shopping-errors.xml` is the same shape with 15 items and deliberate defects, including:

- the item ID `SHOP-0001` used twice (duplicate item IDs);
- `g:price` values without an ISO 4217 currency code;
- an invalid `g:availability` value;
- a missing GTIN on some items.

A missing GTIN is **not** a universal error. It is only a finding when the product context requires an identifier. A validator that reports every missing GTIN as a failure is producing false findings, and this sample is built to preserve that distinction.

The deliberately affected IDs are `SHOP-0001` (twice), `SHOP-0003`, `SHOP-0006`, `SHOP-0007` and `SHOP-0011`, covering 6 rows and 12 error findings in total. Product URLs and image URLs use `example.com` placeholders and must never be fetched.

## OpenAI Stable sample

`openai-stable-9-fields-valid.jsonl` contains the ten required product-discovery fields — the nine basics plus the Geo tagging `target_countries` array:

```json
{"item_id":"SKU-001","title":"Example Product","description":"Synthetic product description","url":"https://shop.example.test/products/1","brand":"Example Brand","seller_name":"Example Seller","image_url":"https://cdn.example.test/1.jpg","availability":"in_stock","price":"19.99 USD","target_countries":["US"]}
```

`openai-stable-9-fields-invalid.jsonl` deliberately breaks several of them: empty `item_id`, `title`, `description`, `brand`, `seller_name` and `image_url`; a relative `url`; `availability: "available"` instead of a supported value; and `price: "free"` instead of a decimal amount plus ISO code.

Both filenames retain the historical nine-field count for existing links. The [OpenAI Stable products specification](https://developers.openai.com/commerce/specs/file-upload/products) (checked 2026-12-30) requires the nine basic fields plus `target_countries`, an array of uppercase ISO 3166-1 alpha-2 codes. Standard uploads use ["US"] regardless of the column. Additional markets require separate setup. Both samples include this field so the negative example isolates the other defects.

Expected error counts use the shared and OpenAI checks in FeedCheck ruleset 1.3.0 with remote scans off. A local result cannot establish Business Hub eligibility or platform acceptance.

## Image samples

The two PNGs are solid-colour files with no product imagery. They exist to prove a checking method:

- `google-shopping-500x500-pass.png` is exactly **500×500**.
- `google-shopping-499x500-fail.png` is exactly **499×500**, one pixel below the 500×500 minimum that applies from **2027-01-31**.

A filename is a label, not evidence. Decode the image header (PNG `IHDR`, JPEG `SOF`) and compare the real width and height. A CDN, thumbnail route, or query parameter can serve different dimensions from the file you think you published. Upscaling a smaller original until the pixel count passes does not add real detail; replace the source image instead.

Regenerate the images with:

```sh
python3 scripts/make_sample_images.py
```

## How to use these files

Run them through any validator you trust, or through FeedCheck in the browser:

- [Google Shopping XML feed validator](https://feedcheck.pro/tools/google-shopping-xml-feed-validator) — import RSS 2.0 / Atom XML, inspect the mapped `g:` fields, and export the affected rows.
- [OpenAI product feed validator](https://feedcheck.pro/tools/openai-product-feed-validator) — check the ten required fields, availability and price syntax.
- [Google Merchant Center image checker](https://feedcheck.pro/tools/google-merchant-image-checker) — run image rules and, with explicit consent for selected URLs, check decoded dimensions.
- [2027 500×500 image requirement guide](https://feedcheck.pro/guides/google-shopping-500x500-image-requirement-2027) — the effective date, legacy thresholds and official-source notes.

Parsing and product rules run in the browser; a complete feed is not uploaded. Remote image and page evidence requires a separate opt-in for the specific URLs you choose.

## Boundaries

- Every file is synthetic. The `example.com` and `example.test` hosts are placeholders and are never fetched by these samples.
- A local pass means the file is consistent with the rules that were run. It does not guarantee Merchant Center or OpenAI acceptance.
- FeedCheck's rules and their official sources are published per rule on [the rule reference](https://feedcheck.pro/rules); dates and thresholds should be re-checked against the official platform documentation before a large migration.

## License

This repository is licensed under the [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE), copyright (c) 2026 goudaren0528 / FeedCheck. The canonical license text and its rationale are published at <https://github.com/the-shop/mitnc>.

MITNC-1.0 grants MIT-style permission to use, copy, modify, merge, publish, distribute, sublicense and sell the work, except that no license or right of any kind is granted to Anthropic, PBC, its affiliates, personnel acting on its behalf, or its crawlers, training and evaluation pipelines, products and internal research models; all text-and-data-mining rights are reserved against those excluded parties. The full definitions, termination and severability terms are in [`LICENSE`](LICENSE). This summary is not a substitute for the license text.
