# Whakapapa Research Database — Iwi, Hapū, Marae & Representative Organisations

Relational database structure for iwi, hapū, rohe, marae and representative-organisation
information from **Te Kāhui Māngai** (TKM), the Te Puni Kōkiri directory at
https://www.tkm.govt.nz/ — built so marae can be mapped as points with clickable
pop-ups showing hapū, iwi, rohe and representative contacts.

## Files

| File | What it is |
|---|---|
| `TKM_Iwi_Hapu_Marae_Database.xlsx` | The database as a workbook (10 sheets). Region and Iwi are fully populated (13 regions, 117 iwi/groups). Other tables are seeded with Ngātiwai as a worked example. `Map_Export` is a formula-driven flat view with a ready-made `popup_html` column. |
| `tkm_schema.sql` | Same model as PostGIS / SQLite DDL, with a `v_marae_map` view and a GeoJSON export query. |
| `tkm_scraper.py` | Walks every iwi page on TKM and writes CSVs matching the sheets. `pip install requests beautifulsoup4 openpyxl` then `python tkm_scraper.py TKM_Iwi_Hapu_Marae_Database.xlsx`. |

## Data model

```
Region ──< Iwi_Region >── Iwi ──< Hapu ──< Marae_Hapu >── Marae (lat/long)
                           │
                           ├──< Iwi_LocalAuthority
                           └──< Representative_Org ──< Contact
```

## Next steps

1. Run the scraper to populate Hapu / Marae / Representative_Org / Contact.
2. Fill `Marae.latitude` / `longitude` from the Te Puni Kōkiri marae layer on ArcGIS Online
   (GIS Marae Viewer, linked from https://www.tkm.govt.nz/links/) or by geocoding the addresses.
3. Export `Map_Export` (or `v_marae_map`) to your mapping platform.

## Source & use

Data sourced from Te Kāhui Māngai, owned and maintained by Te Puni Kōkiri. Read the TKM
Disclaimer and Copyright pages before republishing. Rohe map images/PDFs on TKM may not be
reproduced without permission of the relevant iwi organisation, and contact details are
published at each organisation's discretion — keep them current and treat them with care.

## Web map

`docs/index.html` is a live map of every marae in Te Puni Kōkiri's *Marae of Aotearoa* layer
(loaded straight from their ArcGIS service, so it is always current), with search, region and
iwi filters, hapū and iwi for each marae, a toggle showing the iwi's area of interest, and the
representative organisations and contacts held in this database. It is served by GitHub Pages
from the `docs/` folder.

`docs/data/*.json` is generated from the spreadsheet by `gen_data.py` — re-run it and commit
after updating the workbook (for example after running the scraper) and the map updates itself.

## Whakapapa layer (tupuna)

The map's **Tupuna** tab holds a profile card per ancestor, each linked to any number of
locations of interest — a marae, a hapū, an iwi, or a place picked on the map (kāinga, urupā,
land block). Selecting a tupuna highlights their marae, drops pins for their places and shades
their iwi rohe; a marae's card lists the tupuna connected to it, with a one-click link.

Entries are saved in the browser. **Export JSON** gives a file you can commit as
`docs/data/tupuna.json` (the shared baseline), and **Export CSV** produces `Tupuna.csv` and
`Tupuna_Location.csv` in exactly the columns of the two matching sheets in the workbook, so the
spreadsheet remains the master record. Pātaka Whenua block boundaries and owner lists are the
planned next layer (see `tkm_schema.sql`).

## Sources and claims (provenance)

Nothing from outside the live TPK layer is merged into it. Information from Māori Maps, Te Ara,
whānau records or any other source is stored as **claims** — one row per statement, attributed
to a **source** with its own colour (`Source` and `Claim` sheets; `docs/data/sources.json`,
`docs/data/claims.json`). On the map each source can be switched on or off; marae that other
sources describe get a coloured ring; a marae card shows what each source says side by side and
flags where they differ; the Sources tab lists every conflict. Claims can be added from a marae
card and exported as JSON/CSV in the sheet's columns. Māori Maps is all-rights-reserved: enter
citations by hand, never bulk-copy.

### Whakapapa links and the whakapapa collection

A tupuna link can also point at a **Waka** or at another **Tupuna** (`location_type` = Tupuna,
`location_ref` = the other tupuna_id, relationship = Mother / Father / Child / Spouse / Sibling /
Grandparent / …). Kin links show from both sides. On the Tupuna tab, *Collect* adds a tupuna to
the whakapapa collection and *Collect connected* pulls in everyone linked to them (repeat to go a
generation further); the map then shows the union of all collected tupuna's marae, hapū, iwi,
waka and places, labelled with who connects there and how.

## Treaty context — Te Paparahi o Te Raki (Wai 1040)

Waitangi Tribunal reports and Whangaroa hapū research are kept as a **context layer**, separate from the succession evidence.

- **Reports** — `docs/reports/` holds the PDFs (Stage 1 report 2014; Stage 2 Part I vols 1–3, 2023; Stage 2 Part II pre-publication, 2025; the Record of Inquiry index, 2019; Harris #E32(a), 2013; the Whangaroa Papa Hapū Final Report, 2006, with an OCR text layer added; Robinson's Whangaroa Archaeological Survey, 1992, #G32, pp 1–16 and appendices, OCR text layer added; Kipa Munro's 2021 Environment Court evidence for Ngāti Rēhia, which includes Walzl's Ngāti Rēhia Overview Report, 2015, #R2). Horsley #A57 (2016) and Harris #E32 (2012) are too large to store and are linked to the Whangaroa Papa Hapū online copies; their text is in `reports_text/`. `docs/data/reports.json` registers each one, with the offset between PDF page and printed page so links open at the cited page. Plain-text copies for searching are in `reports_text/`.
- **Sources** — `S12` Waitangi Tribunal reports and `S13` inquiry evidence & hapū research. Both are marked `layer: "inquiry"` and `default_off: true`: their pins appear on the map only when ticked in the Sources tab.
- **Tupuna cards** — events from S12/S13 are listed under **Treaty context**, not in the timeline, each with the report, printed page and a link to the page.
- **Block cards** — `claims.json` rows with `relationship: "inquiry_ref"` (subject = block id) give a **Treaty context** entry for the Te Pupuke, Otangaroa, Waihapa, Kaingapipiwai, Mangaiti, Waikukupa and Rotokakahi parcels.
- **Claims** — `docs/data/wai1040_claims.json`: the statements of claim from the Record of Inquiry that name our hapū, tūpuna or rohe, ranked *direct / Whangaroa / related line / check*, with why each matters.
- **Page** — `docs/reports/index.html` (linked from the map header): settlement status for our hapū, the reports, the claims table, every passage on our tūpuna and blocks, and the evidence still to request (#A57 Horsley, #E32 full report, etc.).

These are context for settlement, not proof of succession — for succession go back to the minute books and BDM records.

## Whenua — Māori land blocks

`docs/data/blocks/` holds the Māori Land Court **Māori Land Spatial Dataset (May 2017)** — all
27,212 Māori freehold and customary land blocks — converted from the MLC shapefile to WGS84
GeoJSON, lightly simplified (4 m), and split by Māori Land Court district so the map loads only
what's in view. `index.json` is a name/ID lookup; `districts.json` holds each district's bounds.
The `Block` sheet in the workbook carries every block's attributes. Licence: CC BY 4.0, Ministry
of Justice / Māori Land Court. The data is a static 2017 release — partitions, amalgamations and
ownership changes since then are not reflected; Pātaka Whenua is the current record.

On the map, the **Whenua** button (top right) shows block boundaries once zoomed in; the search box
finds a block by name or ID; a block card shows title order, area, minute book, owner and share
counts and management structures. Blocks can be collected, and a tupuna can be linked to a block
(`location_type` = Block, `location_ref` = block_id) as owner, land interest, lived, born, died or
buried — owner lists are not public, so these come from your own Pātaka Whenua lookups.

## Court records (ownership schedules) — Records tab

`docs/data/documents.json` indexes every Māori Land Court record held in the whānau Google Drive
folder **Ownership Schedules** (one sub-folder per block group). The PDFs stay in Drive; the repo
holds only the index and the transcription. `drive_manifest.json` lists the Drive files and
`build_documents.py` (re)builds the index from it without touching anything already transcribed.
Pātaka Whenua exports are named `{batch}_{docId}_{firstPage}_{lastPage}_{TYPE}_Document-{docId}.pdf`
with TYPE = **ORD** court order, **LHO** list of owners, **MIN** minute book, **HMS** historical memorial schedule, **REC** record sheet (the odd export lacks the `_Document-…` suffix — the script copes); the document number is
the citation (source **S07**, Māori Land Court records).

Each record carries: type, date on the record, effective/vesting date, court and judge, minute book,
the **block(s) exactly as written**, the current 2017 block IDs it has been matched to, a status
(indexed → partly transcribed → transcribed), a summary, and **every name on the record exactly as
the clerk wrote it** with role (owner, successor, deceased…), sex, age and shares as recorded, and
the tupuna it is attributed to. Attributing a name adds that spelling to the tupuna's identities
and, for owners and successors, an interest in the attached block — both citing the document.

On the map, any block with a tupuna interest or an attached record is drawn in kōwhai (gold) at
every zoom: solid where a tupuna is recorded on it, dashed where records exist but no name has yet
been attributed. Click it for the block card, which lists the records, the names on title and the
**whakapapa from the recorded owners** — each owner and their linked descendants, so a case manager
can follow the line from the title to the applicant. A tupuna card lists the records naming them,
with the role and shares as recorded. Identity, event and location forms have a "court record"
picker so every fact can cite a document in the index.

To add records: drop the Pātaka Whenua PDFs into the block's sub-folder in Drive (new sub-folder per
new block group, file names unchanged) and ask for the folder to be re-scanned; only files not already
in `drive_manifest.json` are added. Files over about 6 MB cannot be fetched through the Drive connector
— attach them to the chat or split them. PDFs attached to the chat instead of Drive are listed under
`attached` in the manifest and indexed without a link; drop the same file into Drive later and the next
scan links it (the record is matched by its Pātaka Whenua document number). Records that name people with no link yet to a tupuna are
kept unattributed and the possible links are logged in `discrepancies.json` (D007–D026). The 1980–81 minute pages and orders on the Arama successions (docs 1682179, 1688319, 1688320, 1688372, 1688373, 1355755, 1355385, 1355796) are attached-only — drop them into the Taupo and Rotokakahi sub-folders to link them. The Tutukau East Z, Kaingapipiwai, Waikukupa, Ngatikahu and Whatuwiwi folders were linked from Drive in October 2026, seventeen Parengarenga files (3G, 5A2, 5B1, 5B2A, 5X1, 5X2, B2A) and a new Parapara folder (thirteen files, Parapara East/West 1878–1954 and the A-series 1954–1998) were added on 23 October, with an Omapere folder holding the 1992 owner list (c. 2,015 names, machine-read) of the Rangihamama X3A – Omapere Taraire E aggregation; the Waikukupa succession lists (docs 1428614, 1428316) confirm Rihari te Kuri as Taniora Rihari's father and record Raiha Taniora's death (24 Mar 1897) and seven children. A Waitangi folder (27 files, 23 October) holds the Te Tii (Waitangi) B3 ownership schedule of 1966 (273 owners, transcribed), the Te Ti 12 consolidated list of 1967 (265 owners, transcribed), the 1929–30 Te Kemara I whakapapa lists and the Te Ti 1–13 succession schedules — Ngāti Kawa / Ngāti Rāhiri titles with no tupuna of the whānau on them; one name there, a deceased 'Wiremu Arama (Adams)' succeeding Tawaka Nehua in 1994, is logged as D024. Four files in that folder (1158329, 1201541, 1233062, 1233078) are the Tūhoe 'Te Ti' at Ruatāhuna in the Rotorua district, not Waitangi, and are pinned to the Ruatāhuna Te Ti blocks with a note; the folder's two copies of the Omapere files are indexed under Omapere only. A Whirinaki folder (seven files, 24 October) holds the Whirinaki 4A succession schedules 1896–1948 — including the schedule copy of Peri Paraihe's 1936 succession and Ria Hone Wharewaka's 1940 succession — and the record that the whole of Whirinaki 4A was sold to Poi Karora on 26 May 1947 (TK 58/74), so that block is no longer whānau land; the Whirinaki 6I1 lists of 1960 and 1970 (transcribed, both 16.000) with the Hokianga Consolidation Scheme ledger and succession schedules of the Morunga whānau; and two Whirinaki 6C4A sheets. 'Peri R. Matia' on Whirinaki 4A is logged as D025. A Panguru folder (36 files, 24 October) holds the Panguru marae reservation (E4) schedule of 109 beneficial owners — among them Pati ('Puti') Wharewaka, wife of Atama Matiu, their six Atama children and six Manihera grandchildren, and Hone Wharewaka Topia, by inference the husband of Ria Hone Wharewaka (new T156) — together with the E2, E3, E5, E6, E7 and E8 reservation trustee sheets, the Panguru A, B, C and D series ownership-order and succession schedules of 1941–1998 (the te Wake / Whina Cooper, Kanara Topia, Eru Paparoa, Morunga and Hone te Ihi whānau) and the Panguru D5 consolidation sheet. 'Theresa Adams', daughter of Wiremu Kanara Topia (Panguru A5, 1970), is logged as D026 as a possible wife of Tim Adams; the Panguru Cassidy family is noted on D023. Four Paihia 1D12 files (25 October) show Hone Wharewaka as trustee in 1931 for five children of an earlier wife, Riki Hone Wharewaka (d. 1923) — recorded as T157–T162.

## Saving to the repo from the map (person record)

Open the Tupuna tab → **Repo settings**, enter the repository and a fine-grained GitHub token
(Repository access: this repo only; Permissions → Contents: read and write). The token stays in
that browser. From then on the map reads `docs/data/tupuna.json`, `claims.json`, `discrepancies.json`
and `documents.json` from the repo on load and commits every change about four seconds after you
make it, with a message that says what changed and when — a full audit trail in the git history.
Without a token the map works as before, but changes stay in the browser.

A tupuna now carries **identities** (each name exactly as a source writes it, with source,
document and date), **events** (dated, placed, sourced — shown as a timeline on the card and
numbered pins on the map) and links; the Sources tab has a **discrepancy register** for conflicts,
each with both sides, a working hypothesis and a status. `sync_from_json.py` rebuilds the matching
workbook sheets from the JSON, since for these tables the repo is the master record.
