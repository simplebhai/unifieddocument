# Multi-Agency Regional Growth & Policy Coordination Platform

A workspace for reading the plans of several governing bodies side by side across the whole National Capital Region:
Delhi (DDA), Haryana (DTCP, 26 development plans), Uttar Pradesh (state rules and the Noida, Greater Noida and YEIDA
authorities, plus the Delhi–Meerut corridor pilot with GDA and MDA), Rajasthan (BIDA and UDH), the NCR Planning Board
and the national model codes (MoHUA, BIS). 179 documents, 10,200 indexed pages, 114 page-cited rule cards.

## What works now

1. **Rule lookup (standard form)** – pick a region, a land use and a rule (FAR, ground coverage, height, setbacks,
   density, parking, road width, plot size, green belt, conversion charges, development fee). The app shows what
   each governing body provides, word for word, with document, legal status and PDF page. A grid shows at a glance
   which body has which rule, and a bar chart shows how many pages carry it.
2. **Ask a question** – the same answer for a question in your own words, plus the other matching passages.
3. **Conflicts and alignment** – what each body says on a topic, which document prevails under the Acts
   (`data/precedence.csv`, each rule with its source page), a warning when the prevailing document is a draft, and a
   suggested policy clause. With a local model it also reports conflicts, alignments and gaps and drafts the clause.
4. **Documents** – every document tagged by region, governing body, jurisdiction, sector, type, legal level and year.
5. **Any region** – documents carry a region. State-wide and NCR-wide documents apply to every region inside them.
6. **Automatic intake** – give a link (Documents tab, or `data/sources.csv`) or drop a PDF in `source_pdfs/`. The
   app downloads it, works out how to read it (real text, scan in English or Hindi, or Hindi in a legacy font),
   suggests title, type, legal level, draft status, year and language, extracts the text and re-indexes.

No cloud service is used. Everything runs on one computer.

## Run

```
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://localhost:8000 (in Codespaces, open the forwarded port 8000). The search index is built on first start
from `data/pages/`.

### The local AI model

The app uses a ready open model that runs on the laptop through [Ollama](https://ollama.com). Nothing is sent online.

```
ollama pull llama3.2:3b          # about 8 GB RAM; use qwen2.5:7b on 16 GB or more
OLLAMA_MODEL=llama3.2:3b uvicorn app.main:app        # Windows PowerShell: $env:OLLAMA_MODEL="llama3.2:3b"; uvicorn app.main:app
```

With the model on, search adds a written summary and the Conflicts tab adds findings and drafted clauses. The model
only reads the passages the search finds and must cite them; the order of precedence is fixed by the rule table.
Without the model the app still works and shows passages, precedence and template clauses.

The findings are a planning aid, not legal advice. Check each one against the cited pages.

## Adding documents and regions

- In the app: Documents tab, "Add a document": link, governing body, region.
- In bulk: add rows to `data/sources.csv` (url, file, body, region, jurisdiction, sector) and run
  `python pipeline/auto.py`. PDFs you already have go in `source_pdfs/`.
- Needs poppler-utils and tesseract with the Hindi pack (`sudo apt install poppler-utils tesseract-ocr tesseract-ocr-hin`).
- New rows in `data/manifest.csv` are marked `tagged_by=auto`. Check the suggested type, legal level and status,
  because the order of precedence depends on them.
- A new region needs its own precedence rules where its Acts differ: add them to `data/precedence.csv`.

## Known limits

- Scanned documents are read by OCR. Words are mostly right but figures can be wrong; check them against the PDF page.
- Raster map sheets have little or no searchable text. They are listed in the repository with their tags.
- Page numbers are PDF page numbers, not the numbers printed on the page.

## Regulatory matrix (first tab)

Click the map (authority area, RRTS station influence zone, or the track strip) or pick a place. The app works out which jurisdictions overlap that point and shows only the documents that govern it. Switch between FAR/FSI, Ground coverage and height, Setbacks and road widths, Permissible land use, and TOD and economic incentives. Each document is a card with base and maximum tables, conditions, purchasable allowances, its place in the order of precedence, draft or published status, and PDF page citations. Conflicts, unlocks and checks are flagged above the cards.

Map engine: the map is drawn with GeoLibre's headless engine (opengeos/GeoLibre, MIT; MapLibre GL JS 6). Rebuild the bundle with `sh geolibre/build.sh` (Node 20+); output goes to `app/static/geolibre/`. Basemaps are Esri streets and imagery tiles (keyless, need internet), or none.

Data: `data/regulations.json` (built by `pipeline/build_regulations.py` and `pipeline/ncr_cards.py`, every figure cited to a PDF page), `app/static/geo.json` (OSM tehsils, stations, 1.5 km and 500 m influence zones on the Delhi–Meerut corridor) and `app/static/ncr_districts.json` (the 24 NCR districts and Delhi, Census 2011 boundaries from DataMeet, CC-BY 2.5 IN, each tagged with its state and the development plan loaded for it). Clicking a district gives the state (so Delhi, Haryana, UP or Rajasthan cards apply), the district's plan body and the NCR-wide documents. Limits: district boundaries are 2011 (Hapur, Shamli, Charkhi Dadri, Khairthal-Tijara and Kotputli-Behror sit inside their parent districts); notified development-plan areas are not drawn, so a district stands in for its plan; only the Delhi–Meerut RRTS alignment is drawn; GDA has map sheets only. Base-map tiles need internet on your machine; the vector layers work without them.

## NCR document set

`C:\IITK\THESIS\DOCUMENT\NCR` on the author's PC holds 154 official PDFs (about 900 MB), listed with their source links in `data/sources_ncr.csv` and tagged in `data/manifest.csv` (`pipeline/ncr_manifest.py`). Per-page text is in `data/pages/<doc_id>.jsonl` (`src` = text, ocr, empty or unread); text pages were extracted with pdftotext, scanned pages with tesseract (eng, or hin+eng for Hindi notifications). Three large scans were left unread (the UP construction manual, the Hindi copy of the 2026 model regulations, and a duplicate of the UP TOD policy).

What the cards cover, by state:

- **Delhi**: MPD-2047 (notified 20 Aug 2026) development control norms for residential, commercial, industrial, warehousing and LDA; setbacks; parking (Table 11.7); TOD (ch. 4.2), High Density Corridor (ch. 4.3), land pooling (ch. 4.1), TDR and regeneration; mixed-use streets; the TOD Policy of 6 April 2026 and its charges (Rs 10,000 per sq m); UBBL 2016 green-building and high-rise provisions.
- **Haryana**: Haryana Building Code 2017 as consolidated to 13 Aug 2026 (FAR, coverage, setbacks, parking, green incentives); TOD Policy 2016 with its 2017–2026 amendments (RRTS corridors to Bawal and Karnal); TDR Policy 2021; Mixed Land Use Policy 2026; Affordable Housing Policy 2013; DDJAY 2016; NILP 2024; GMUC Development Plan 2031 and the populations of the other loaded plans.
- **Uttar Pradesh**: the 2025 model byelaws (existing cards); the Model Building Regulations 2026 for industrial development authorities (group housing base FAR 3.50, industry, commercial, parking, mixed use); the Noida and YEIDA regulations kept for earlier allotments; the UP TOD Policy 2022 (Hindi scan, OCR); Noida MP 2031, Greater Noida Draft MP 2041, YEIDA MP 2041.
- **Rajasthan**: BIDA Model Building Bye-Laws 2021 (Hindi gazette), the BKT master plan, Township Policy 2024.
- **NCR and national**: Regional Plan 2021 policy zones, green buffers (Table 17.11) and transport; National TOD Policy 2017; Model Building Bye-Laws 2016.

Cross-state flags on the Conflicts tab compare TOD zone widths, TOD FAR, group-housing FAR, parking norms and the Regional Plan buffers. Not obtained: URDPFI Vol I, the Rajasthan Model Building Regulations 2025, the Alwar, Hapur-Pilkhuwa and Bulandshahr-Khurja master plans and the Delhi Sub-Regional Plan (see the failed rows in `data/sources_ncr.csv`).

## Tabs

- **Regulatory matrix**: click-to-compare map with 16 planning parameters (FAR, coverage and height, setbacks and roads, land use, TOD, parking and basements, layouts and subdivision, open space and green cover, community facilities, EWS/LIG and affordable housing, water, energy and environment, fire safety, heritage and rivers, fees and charges, TDR, pooling and extra FAR, permissions and process). All cards come from `pipeline/build_regulations.py`, each figure cited to a PDF page.
- **Find a rule**: a grid of governing bodies against the 16 parameters, for a chosen region and land use. Dark cells are page-cited rules with figures or conditions, light cells are notes (map sheets, scans, statements). Click a cell or a row to read the rules, or search them by keyword.
- **Ask a question**: matching curated rules first, then the full-text passages (including Hindi documents).
- **Conflicts and alignment**: the flagged conflicts and checks, a grid of which body covers which parameter (dashes are gaps), and the order of precedence. The old passage-by-passage comparison is kept under "advanced".
- **Documents**: the library, with the parameters each document feeds.

Not yet covered by curated rules: use-specific standards (hotels, cinemas, petrol pumps, hospitals, schools, farmhouses), EV charging, accessibility, structural safety, and most of the Noida, NCRPB and GDA documents (map sheets and scans give no figures).
