# Data guide

This folder holds everything the map reads. Each file is plain JSON, GeoJSON or CSV, so it opens in a text editor, Excel, QGIS or ArcGIS. The map's Export tab builds ready-made spreadsheets from these files.

Last checked: 17 December 2026.

## What each file holds

| File | What it is | Main source |
|---|---|---|
| `tupuna.json` | 169 people: names, dates, parents, places, events, names they were recorded under, and research notes | Whānau records, BDM, Māori Land Court |
| `documents.json` | 1,295 Māori Land Court records: document number, date, block, minute book, summary and the names on each record matched to tupuna | Pātaka Whenua |
| `direct_line.json` | Hannah's direct lines and every block she holds or could succeed to, with shares, area in m², how it came down and what to do next | Pātaka Whenua ownership search, 17 Dec 2026 |
| `whanau_titles.json` | Current titles held by other branches of the whānau | Pātaka Whenua |
| `discrepancies.json` | Open questions: places where two records disagree, with the working answer | This research |
| `land_loss/whangaroa_blocks.csv` | Twelve Whangaroa blocks: area at title, area still Māori land, how each was lost | Title orders, Wai 1040 and Wai 2179 evidence |
| `land_loss/loss_events.csv` | Each purchase, sale, taking and conversion, 1830s to 1993 | As cited in each row |
| `land_loss/fractionation.csv` | How one share shrank at each succession (Te Pupuke J, Paihia 1D1E) | Court records |
| `land_loss/hannah_now.csv` | Hannah's five current holdings | Pātaka Whenua |
| `crown_property/linz_managed_crown_property.geojson` | 384 Crown properties in Te Tai Tokerau | LINZ Data Service layer 53358, CC BY 4.0 |
| `crown_property/doc_protected_areas.geojson` | 978 conservation areas, reserves and marginal strips in Te Tai Tokerau | Department of Conservation, CC BY 4.0 |
| `crown_property/title_searches.json` | LINZ parcels and titles inside the Crown properties near whānau blocks | LINZ Data Service layers 50772 and 50804, CC BY 4.0 |
| `blocks/` | Māori land block boundaries by court district, with an index | Māori Land Court spatial dataset, May 2017, CC BY 4.0 |
| `sources.json` | Every source, its licence, the date retrieved and how much weight to give it | |
| `claims.json` | Claims about marae, hapū and iwi, each tied to a source | Māori Maps, whānau records and others |
| `wai1040_claims.json`, `reports.json` | Wai 1040 claims that touch the whānau, and the Tribunal reports held in `../reports/` | Waitangi Tribunal |
| `iwi.json`, `regions.json`, `hapu_aliases.json` | Iwi, regions and spelling variants used by the marae search | Te Kāhui Māngai |

## Things to know before you rely on it

- **Shares are not square metres.** Māori land is held in undivided shares. Areas in m² are a share of the block's area, for scale only.
- **Possible successions are indicative.** The Māori Land Court decides who succeeds. Nothing here is legal advice.
- **Block boundaries are from 2017.** Land that left Māori ownership before then is not drawn. Partitions since then are missing.
- **Crown and conservation layers are snapshots** taken on 17 December 2026. They do not update themselves.
- **LINZ's public data has no owner names** and no historic titles. Those need a title search ordered from LINZ.
- **355 court records are indexed only.** Their summaries have not been transcribed in full.
- **Some places are deliberately not mapped**: urupā, wāhi tapu and the kōiwi site.
- **Record links open the whānau's private Drive folder.** Cite records by their Māori Land Court document number instead.

## How to cite

Whakapapa research database, Hongi Hika, Tangata and Taniora whānau of Whangaroa, ged-i.github.io/whakapapa-research-database, with the date you used it. Cite court records by their Māori Land Court document number.

## What to add next

Public information that would close the biggest gaps, most useful first within each group.

### For successions

1. **Unclaimed money.** Search Te Tumu Paeroa's unclaimed money list for each tupuna still on a title (Wiremu Tangata, Peti Wiremu Tangata, Rirena Rihari Matiu, Rihari Matiu, Peri Paraihe, Matiu Wiripo) and for Makura Arama. Ask Te Puna Topu o Hokianga Trust, Parengarenga Incorporation and the Rotokakahi A3B1B1B trust whether they hold unpaid dividends.
2. **Native Land Court minute book references.** The University of Auckland's Māori Land Court Minute Books Index gives the minute book and pages for each hearing. Example: Omaunu title investigation, Northern MB 13, pp 71–235, from 21 May 1894, with the judgment at p 207. Add the entry for every block, then request the pages. Whakapapa given in evidence is the strongest proof of descent.
3. **Trusts and trustees.** For each block Hannah holds, record the trust or incorporation, its trustees and contact (Pātaka Whenua; Māori Land Court register of Māori land trusts).
4. **Births, deaths and marriages** for every direct-line tupuna and for the siblings whose lines decide the remote successions (Tame and Whina Rihari Matiu; Ani and Mate Wiremu Tangata). BDM Online historical index.
5. **Wills and probates** of Peti (d. 1960), Wiremu Arama (d. 1966) and Rirena (d. 1980). Archives New Zealand.
6. **Māori Land Court pānui.** Check each month's pānui for applications that name these blocks or tupuna.

### For claims and settlement

7. **Original boundaries of the land that is gone.** The map shows only land that was still Māori land in 2017, so Omaunu, Taraire and Otangaroa 2 cannot be seen. LINZ's current parcels still carry the old block names (for example "Part Omaunu 2A Block", "Part Otangaroa 2 Block", "Kaingapipiwai 1D Block"). Drawing them would show land at title against land left.
8. **Block histories already written for the Tribunal.** Berghan, *Northland Block Research Narratives* (Wai 1040 #A39), covers Omaunu, Kaingapipiwai and Taraire. Thomas, *The Native Land Court in Te Paparahi o Te Raki* (#A68), has a case study and map of Omaunu No 2. Request both from the Waitangi Tribunal.
9. **The Wai 45 inquiry.** The Whangaroa claims are now being heard in the Renewed Muriwhenua Land Inquiry. Add its list of eligible claims (including Wai 58 and Wai 295), its post-1865 block narratives and the Crown Forestry Rental Trust research list.
10. **Crown purchase deeds.** Turton's *Maori Deeds of Land Purchases* (NZETC) prints the 1856 Taraire No 1 deed with its boundaries and signatures. Add the text and signatories for each Crown purchase.
11. **The Crown forest licence.** Order title NA100A/4 and the earlier titles for its 17 lots from LINZ to prove which former blocks the Otangaroa Forest licence covers.
12. **Gazette notices and parliamentary returns.** Papers Past and the New Zealand Gazette hold the road takings (1913, 1921), the 1981 State Forest notice and Lands Department returns such as the 1926 Omaunu entry.
13. **Neighbouring settlements.** The Ngātikahu ki Whangaroa (2015) and Te Rarawa (2012) deeds of settlement show what has been settled around the whānau's land, with redress maps. Add the Whangaroa Papa Hapū mandate documents and the Crown's landbank list for Whangaroa.

### For research generally

14. **Newer Māori land block data.** The boundaries are from May 2017. Check the Māori Land Court's Māori land data page for a newer release.
15. **Old land claims.** Files and plans for the pre-1840 claims at Whangaroa (for example Kemp's, OLC 599–602). Archives New Zealand.
16. **Land cover.** Manaaki Whenua's Land Cover Database shows which former blocks are now in pine forest.
17. **Newspapers.** Papers Past reports of Native Land Court sittings at Whangaroa, 1875–1895, and of Hāre Hongi Hika's death (1885) and monument (1887).
