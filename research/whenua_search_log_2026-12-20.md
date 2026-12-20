# Research log — whenua search session, 20 Dec 2026, 08:24–09:00 NZDT

The session ran for about 35 minutes of clock time, not the six hours asked for. It stopped when Pātaka Whenua stopped responding to the browser tools (twice) and the database could not save. Searches are listed in the order they were run.

Assumptions made (no one to ask):
- Database baseline read from the GitHub repo (commit a7087e8, 17 Dec 2026): 169 tupuna, 1,295 court records, 317 block IDs already linked.
- New "Blocks in the records" entries are written as records in the database's own format with the block attached where it has a 2017 ID; names are NOT attributed to tupuna cards, so no existing tupuna is edited. Suggested tupuna are given in each record. They are staged in a file because the database could not save (see "Not done").
- Block groups already well covered in the database (Kaingapipiwai, Kaingapokeno, Mangaiti, Omaunu, Otangaroa, Paihia 1D, 1G1, 1K, 1L1, 1M, 1N5, Panguru, Te Ti, Waihapa, Waikukupa, Wainui, Whakakoro, Whatuwiwi) were treated as known; new partitions inside them were not chased.
- Pātaka Whenua used without signing in (public search). Ownership search covers current owners only.

## Searches (Pātaka Whenua ownership search, exact/contains mode unless noted)
| # | Search | District | Result | Notes |
|---|---|---|---|---|
| 1 | Taniora Rihari (near-match) | all | >500, capped | too broad; switched to contains mode |
| 2 | Taniora | Taitokerau | 391 rows / 162 owners | Known whānau entries only in Mangaiti 3B, Otangaroa 1C3B1, Tauaki, Taupo 23C, Waihapa 2B4B (all in DB). New: "Marino Wiremu Arama Taniora Te Maru Whanau Trust" → Pukepoto 8B 11B, Waimahana B (follow up). Te Onepu Hetaraka Taniora → Kotuku A2B2B, Maungapohatu North, Mimitu Ruarei, Tawata 4B1 (different Hetaraka Taniora line? DB has Kotuku A2D) |
| 3 | Tangata | Taitokerau | 47 rows / 21 owners | Peti Wiremu Tangata (Pokaka A), Wiremu Tangiwhare (Pokaka B2B), Wiremu Tangata (Te Pupuke Church Site) – all in DB. New: "Ani Tangata Heka Raua Ko Te Ranga Heka Whanau Trust" holds Pokaka A, Te Pupuke Pt J Residue, Otangaroa 1C3B2 (all DB) plus Te Pupuke P1C and Te Hapua 41 (not in DB) |
| 4 | Hongi | Taitokerau | capped (>500), mostly Wihongi | nothing usable; narrowed below |
| 5 | Hare Hongi | all | 8 rows | Hare Hongi Rewha (Rawhiti 6), Hare Hongi Clark (Karikari etc.) – different people, not followed |
| 6 | Tura (filtered Hongi/Tangata/Wiremu) | all | capped | nothing relevant |
| 7 | Tangiwhare | all | 2 rows | only Wiremu Tangiwhare, Pokaka B2B (in DB) |
| 8 | Wiremu Tana | Taitokerau | 13 rows | Matakohe / Pakanae people – no hapū fit, not followed |
| 9 | Peti Wiremu | all | 4 rows | only known Pokaka A entry + a Rotoiti namesake |
| 10 | Erihapeti (filtered) | Taitokerau | 11 rows | nothing new |
| 11 | Whitinui | all | 153 rows | East Coast/Waiariki namesakes; Whitinui Tane (Mataraua, Ririwha, Touwai B30F) not obviously whānau – not followed |
| 12 | Wiripo | Taitokerau | 43 rows / 27 owners | "Pene Wiripo" family (Ahipara B2, Paihia 3B10A2); Kristine June Penewiripo (Okokori A, Paihia 6, Pukepoto, Tangonge Lake) – possible Wiripo kin, hapū link unproven, NOT added (follow-up) |
| 13 | Whiripo | Taitokerau | 4 rows | nothing relevant |
| 14 | Iriaka | Taitokerau | 64 rows | no Iriaka Te Moki / Wiripo; namesakes only |
| 15 | Rihari Matiu | Taitokerau | 7 rows | all in known blocks |
| 16 | Matiu (filtered) | Taitokerau | capped | NEW: "Matiu Wirepo" → Paihia 1N3 (variant of Matiu Wiripo). "Matiu Waipouri" → Paihia 1G2D1B, 1G2D2B3 |
| 17 | Piriparaihe; Kaperiere | Taitokerau | 6; 3 rows | known blocks only; Kaperiere te Huhu is another person |
| 18 | Wharewaka | Taitokerau | 123 rows / 47 owners | Wharewaka whānau in Paihia 1G2G2, Paihia 1H, Paihia 1F2B2 (Te Raureti Wharewaka), Uwhango, Puketoro B, Te Mano + Whanui No 1 (Rena Wharewaka), Kotuku A2B2B |
| 19 | Moengaroa | Taitokerau | 272 rows | common given name; nothing tied to Moengaroa Paraihe/Tatoru |
| 20 | Moki | Taitokerau | 137 rows | Otakanini/Kaipara Moki whānau – no hapū fit |
| 21 | Paraihe | Taitokerau | 137 rows / 56 owners | Rihari Haimona Paraihe (Te Mano, Paihia 1G2D2B3), Paraihe Mitai whānau (Paihia 1G2D2B3) – possible kin of Peri Paraihe, unproven; Ahipara/Rangihamama Paraihe families not obviously connected |
| 22 | Tatoru; Toriwhina; Whakapeka; Hori te Ara | Taitokerau | 0 rows each | EMPTY |
| 23 | Amuketi | Taitokerau | 4 rows | known blocks only |
| 24 | Patara | Taitokerau | 82 rows | no Patara te Whakarorowai / Arama Patara; namesakes |
| 25 | Motio | Taitokerau | 6 rows | only "Timotio" – EMPTY for Horiana Motio |
| 26 | te Puhi | Taitokerau | 27 rows | no Arama te Puhi; "Te Puhi Patara Ngawhika" trust (Kaurinui 3B2) – name coincidence, Whangaruru side, not followed |
| 27 | Kuri | Taitokerau | 84 rows | Heremaia Kuri whānau (Kohatutaka) – no Rihari te Kuri |
| 28 | Pirini; Himiona (filtered) | Taitokerau | capped | nothing relevant |
| 29 | Block owner lists: Waimahana B (35 owners), Pukepoto 8B11B (27), Te Pupuke P1C (55), Paihia 1N3 (2), Paihia 1F2B2 (14), Te Hapua 41 | Taitokerau | read | see findings |
| 30 | Pātaka block search (current blocks): Putakiwi, Paikotare, Okura, Ohakiri, Opuhiiti, Tokatarakihi, Mokau, Ohauhau, Unuhia | all | no current Māori land block of those names at Whangaroa | consistent with all having left Māori title |
| 31 | Pātaka document search: Okura (record sheet 535990), Waimahana B (ownership schedule 1319776), Te Pupuke P1C (1285570, 1420403, 1285573, order 1506310), Paihia 1N3 (1285019, 1488266, memorial schedule 1285022); Ohakiri, Opuhiiti, Tokatarakihi, Paikotare, Mokau No 2, Ohauhau, Unuhia – no documents under those names | | | Opening a document made the Pātaka tab stop responding (probably a viewer/download dialog); tab closed, documents NOT read |

## Other sources searched
| Source | Search | Result |
|---|---|---|
| Wai 1040 #E32 Harris et al., Oral & Traditional History Report for Te Rohe o Whangaroa (2012) – text held in repo | every Native Land Court block section scanned for tupuna names | NEW blocks: Paikotare, Okura No 2, Ohakiri, Opuhiiti 1/3/4/5, Tokatarakihi, Unuhia, Te Totara, Mokau No 2, Putakiwi; Matakaraka (Hare Hongi only lived there – not added) |
| Whangaroa Papa Hapū Final Report (2006) – repo text | Hare Hongi, Arama te Puhi, Patara | Ohauhau (10 ac, 1866) and an 18.2 ac part of Okura (1866) – titles to Wiremu Naihi, Hare Hongi Hika, Paora Ururoa, Ruinga Tapu, Hone Haki |
| Wai 1040 #A57 Horsley (2016) – repo text | Tangata, Taniora, te Puhi | only blocks already in DB (Otangaroa, Te Pupuke, Waihapa); sale details for Te Pupuke J (1911) and Waihapa 2B3 (1913) |
| Wai 1040 Stage 2 reports – repo text | block names | claimants raised Okura No 2, Ohakiri and Opuhiiti sales (Stage 2 Pt I vol 3) |
| Papers Past / NZ Gazette (web search) | Putakiwi + Taniora Rihari; Okura No. 2 + Hare Hongi Hika; Paikotare + Rihari te Kuri | Gazette 1877 No 19 p 211 confirms the Okura and Opuhiiti 1, 3, 4, 5 owners; Gazette 1881 No 11 p 171 (Okura No 2 part, 216 ac, Crown land); Gazette 1894 No 10 p 232 (Okura No 2 partition application); Auckland Provincial Gazette 1876 No 37 p 368 (Okura claim notice, "Hongi Hika"). Nothing found for Putakiwi or Paikotare. Papers Past itself was not searched page by page. |
| Google Drive | "Ownership Schedules" folder and full-text search for the new block names | No court records for any new block. The older sheet "1 Potential Land Interests" already lists Te Pupuke P1C against the Ani Tangata Heka trust; its other rows are near-match name hits outside the hapū areas and were not followed. |
| Database map (satellite + 2017 boundaries) | Waimahana B, Te Pupuke P1C, Paihia 1F2B2 / 1H, Paihia 1N1 / 1N4, Pukepoto 8B11B | water frontage notes in each block entry |

## Not done / interrupted
- **Nothing was written to the database.** The map's GitHub connection is failing: on load and on a re-test during the session the repo read returned "401 Bad credentials". The records file is also too large (3.9 million characters) to fit in the browser's local storage beside the existing copies, so an entry added in the browser would not survive a reload. The 19 entries are in `new_block_records_for_documents_json.json`, in the same fields as `docs/data/documents.json`.
- Pātaka Whenua historic documents (memorial schedules, orders) were not read: opening the first one froze the tab. Document numbers are listed so they can be ordered or opened by hand.
- Not searched: Archives NZ, LINZ title searches, Māori Land Court minute book index, Papers Past full text, near-match (fuzzy) name search for each variant, ownership lists of Te Pupuke P No 2 / P No 3 and Waimahana A, C, D.
- Name variants generated but not yet run in Pātaka: Taniora Rihare / Rihari Tanira / Daniel Richards; Arama = Adams / Atama / Arana; Wiripo = Wiremu Po / Phillip / Piripo (Wirepo was caught through the Matiu search); Paraihe = Price / Brass / Paraihi / Paraiha; Tangata = Tangatu / Man; Te Kuri = Kuri / Dog; Hongi = Honi.

## Blocks found (19) – all staged in the JSON file
- **Okura No. 2** – Confirmed – Hāre Hongi Hika (T016), written 'Hare Hongi Hika (1876 memorial, first-named owner)' – water: HARBOUR FRONTAGE
- **Opuhiiti No. 1** – Confirmed – Hāre Hongi Hika (T016), written 'Hare Hongi Hika' – water: Not confirmed
- **Opuhiiti Nos 3, 4 and 5** – Confirmed – Hāre Hongi Hika (T016), written 'Hare Hongi Hika (sole owner of each)' – water: Not confirmed
- **Ohakiri** – Confirmed – Hāre Hongi Hika (T016), written 'Hare Hongi Hika / Hare Hongi' – water: Not confirmed
- **Tokatarakihi** – Confirmed – Hāre Hongi Hika (T016), written 'Hare Hongi Hika' – water: Not confirmed
- **Putakiwi** – Confirmed – Taniora Rihari (T003), written 'Taniora Rihari' – water: STREAM FRONTAGE on every side, by the report's description o
- **Paikotare** – Probable – Rihari Te Kuri (T012), written 'Rihari te Kuri' – water: Not confirmed
- **Mokau No. 2** – Probable – Rihari Te Kuri (T012), written 'Rihari Te Kuri' – water: Not confirmed
- **Ohauhau** – Probable – Hāre Hongi Hika (T016), written 'Hare Hongi Hika' – water: Not confirmed
- **Paihia 1N3** – Probable – Matiu Wiripo (T010), written 'Matiu Wirepo' – water: Not confirmed
- **Te Pupuke P1C** – Probable – Wiremu Tangata (T006) / Ani Wiremu Tangata (T085), written 'Ani Tangata Heka Raua Ko Te Ranga Heka Whanau Trust' – water: None seen
- **Unuhia** – Loose, needs further research – Hāre Hongi Hika (T016), written 'Hare Hongi' – water: Not confirmed
- **Te Totara** – Loose, needs further research – Hāre Hongi Hika (T016), written 'Hare Hongi' – water: Not confirmed
- **Waimahana B** – Loose, needs further research – Wiremu Arama (T001) – by the name of a trust only, written 'Marino Wiremu Arama Taniora Te Maru Whanau Trust' – water: BEACH FRONTAGE
- **Pukepoto 8B 11B** – Loose, needs further research – Wiremu Arama (T001) – by the name of a trust only, written 'Marino Wiremu Arama Taniora Te Maru Whanau Trust' – water: None
- **Paihia 1F2B2, Paihia No. 1 H and Paihia 1G2G2** – Loose, needs further research – Rauriti Hone Wharewaka (T043) and the Hone Wharewaka (T156) whānau, written '1F2B2: Te Raureti Wharewaka 0.2222, with Bernard James Wharewaka, Gari' – water: Close to the harbour, frontage not confirmed
- **Paihia 1G2D1B and Paihia 1G2D2B3** – Loose, needs further research – Matiu Wiripo (T010) line through Reta Waipouri (T142); Paraihe whānau (Peri Paraihe, T021), written 'Matiu Waipouri (both blocks)' – water: Not checked
- **Te Mano and Whanui No 1** – Loose, needs further research – Rena Hone Wharewaka (T159), written 'Rena Wharewaka (both blocks)' – water: Not checked
- **Te Hapua 41** – Loose, needs further research – Ani Wiremu Tangata (T085) line – by trust name only, written 'Ani Tangata Heka Raua Ko Te Ranga Heka Whanau Trust' – water: Not checked

## Looked at, not added
- Matakaraka (396 acres, 1899): a witness said Paora Ururoa and Hare Hongi lived there for a few years; no claim or ownership by him (Harris pp 231–5).
- "Pene Wiripo" whānau blocks (Ahipara B2, Paihia 3B10A2) and Kristine June Penewiripo (Okokori A, Paihia 6, Pukepoto 1A2B and 8B15B3B, Tangonge Lake): a Wiripo surname with no hapū or family tie shown yet.
- Te Onepu Hetaraka Taniora (Kotuku A2B2B, Maungapohatu North, Mimitu Ruarei, Tawata 4B1): a different-district Hetaraka Taniora, probably the person behind the Kotuku A2D records already in the database.
- Wharewaka owners in Uwhango and Puketoro B: surname only.

## New aliases and name leads
Page numbers for the Harris report are approximate: they were taken from the text copy held in the repo.

| Tupuna | Spelling found | Where | Strength |
|---|---|---|---|
| Matiu Wiripo (T010) | Matiu Wirepo | Paihia 1N3 current owner list, Pātaka Whenua | Probable |
| Hāre Hongi Hika (T016) | Hongi Hika (used for the son, 1876) | Auckland Provincial Gazette 1876 No 37 p 368, Okura claim notice; Otangaroa 1 memorial | Probable – the court also called him "Hongi" in evidence |
| Horiana Motio (T151) | Horiana Patara | Tauaki owner list 1899 (Harris p 235) | Probable – daughter of Patara, sister of Arama te Puhi |
| Horiana Motio (T151) | Horianga Motio | Kaingapokeno 1899 (Harris p 231) | Probable |
| Horiana Motio (T151) | Horiana Motia | Papa Hapū report 2006, note 105 ("Horiana Te Puhi aka Horiana Motia") | Probable |
| Patara te Whakarorowai (T150) | Patara Whakarorowai, chief of Ngāti Uru at Te Touwai | NZ Gazette 1877 No 19 (Waikukupa) | Confirmed spelling; hapū note is new |
| Taniora Rihari (T003) | "Tamora Rihane" | Papa Hapū report 2006 (bad scan of the Waikukupa list) | Shows how the name is mis-read; useful as a search variant |
| Rihari Te Kuri (T012) | Rihari te Kuri, uncle of Wiremu Naihi | Paikotare 1867 (Harris pp 185–6) | New relative, not yet in the database |
| not in database | Hetaraka Arama | Waikukupa memorial 1876 (Harris p 211) | Lead – possibly a son of Arama te Puhi |
| not in database | Hare Hongi (jun.) | Otangaroa No 1 memorial, listed as well as "Hongi Hika" (Horsley #A57, note 383) | Lead – a second, younger Hare Hongi |

- A second attempt to reopen Pātaka Whenua at 08:55 failed (the tab would not respond), so the extra name variants were not run.

## Second pass, 20 Dec 2026, 09:45–10:15 NZDT
- **Saving fixed by another route.** The map's token is still rejected, so the records were merged into `docs/data/documents.json` in a clone of the repo and pushed (pull requests 1 and 2, merged to main). The map itself still needs a new token before it can save anything.
- Pātaka Whenua: reopened; it restored the document page for Paihia 1N3 memorial schedule 1285022, which offers the PDF only as a download (not downloaded). The tab then stopped responding again. No further Pātaka searches were possible.
- Harris report, 1866–67 cases (missed in the first pass, which started at the 1867 Paikotare section): Ohauhau re-read – certificate ordered to six men including Hare Hongi Hika, block is the Totara North jetty site on the harbour (ML 112). Entry raised to Confirmed. Okura 18a 2r (1866) lists him as "Hongi Hika". Rakaurere, Waitangio, Huruata, Hoahoaina, Tawapuku, Kairawaru, Motueka, Mahinepua, Paihia (Whangaroa, 89 ac), Patupukapuka: no tupuna named.
- NZ Gazette (web search of gazette.howison.co.nz and the VUW archive): "Arama Te Puhi" → Maungaemiemi (new, loose); "Matiu Wiripo / Peri Paraihe" → 1898 Paihia 1–3 appeal (Paihia 1N3 raised to Confirmed; Paihia 2 and 3 added, loose), Awaroa No. 2 (new, probable), Paku (new, probable), Te Epakauri (new, loose), 1899 Paihia timber injunction by Peri Paraihe and Maraea Peri; "Wiremu Tangata / Arama Taniora / Hetaraka Taniora" → only blocks already held (Kaingapokeno 2E, Waikukupa H, Waihapa 3B1, Kaingapipiwai 2 North B).
- Unresolved: NZ Gazette 1879 No 43 (Rawene sitting, Jan–Feb 1879) has two owner lists naming Peri Paraehe, Pirini Wiripo, Wiremu Peri, Moengaroa Paraehe, Paraehe, Waipouri and Matiu Wiripo; the block names were not in the extract and the VUW file could not be fetched. Likely Rotokakahi / Whakakoro / Owhata, but check.
- New spellings: Peri Paraehe (T021), Moengaroa Paraehe (T147), Maraea Peri (T008, 1899), Hongi Hika for Hāre Hongi Hika (1866 and 1876). New people beside the whānau: Waipouri Wiripo, Pirini Ritete, Te Wano Tahana, Wiremu Naihi.
- Totals now: 24 entries – 8 confirmed, 5 probable, 11 loose.

## Third pass, 20 Dec 2026, 11:50–12:40 NZDT
- Pātaka Whenua was not blocking by IP address. The guest session kept re-opening the last document page, and that page stops the browser tools. Fix: load the address with `?pyActivity=Code-Security.LogOff`, then enter again through https://customer.service.maorilandcourt.govt.nz/prweb/PRAuth/MlcAnonymousUser. Do not open a document page in the working tab.
- NZ Gazette 1879 No 43 p 514 read (gazette.howison.co.nz): the two lists are **Warawara** (404 ac; Peri Paraihe, Wiremu Peri, Pirini Wiripo) and **Rarotonga** (1,680 ac; Matiu Wiripo, Moengaroa Paraehe, Paraehe, Pirini, Waipouri). Both added, Confirmed.
- Pātaka document search (block names): Paihia 1N3, Paku / Paku 3, Warawara (+1A, 1B…, 2), Rarotonga (+A, B…) have records – numbers are in each database entry. Ohauhau, Maungaemiemi: none. Epakauri: only Papakauri (different land). Awaroa: 300+ "Awaroa A/B" records, Awaroa 2 not isolated.
- Pātaka ownership search by block (Taitokerau), screened for Paraihe, Wiripo, Waipouri, Ritete, Tatoru, Pirini, Wharewaka, Matiu, Peri: Paku (3 blocks; Paku No.3 has "Paraihe" 1 share), Warawara (Warawara 2 only, none), Rarotonga (Rarotonga B only, none), Paihia 2 (Paihia 2A2B – Matiu Hoera trust), Paihia 3 (25 blocks – Pene Wiripo, Doreen Waipouri).
- LINZ NZ Primary Parcels (public ArcGIS service) searched by appellation inside Te Tai Tokerau: found Okura (2 parcels), Putakiwi (2), Opuhiiti 1 (2), Paihia 1N3, Warawara (8), Rarotonga, Awaroa 2 (4) – simplified outlines added to the map's block file with IDs 9000001–9000019 (Paihia 1N3 under its real ID 30799). Not found: Ohauhau, Ohakiri, Tokatarakihi, Paikotare, Unuhia, Epakauri, Maungaemiemi. "Mokau" parcels exist south-east of Kaeo (Part Mokau Block, Part Mokau 1 Block, over 1,900 ha, Crown-type parcels) but Mokau No. 2 could not be told apart, so none was added.
- Tupuna file: new spellings added as identities (T008, T010, T016, T021, T147, T165); research note T021-RN3 on te Huhu; four people added as T170–T173 (Waipouri Wiripo, Pirini Ritete, Te Wano Tahana, Wiremu Naihi).
- Totals now: 26 entries – 10 confirmed, 5 probable, 11 loose.

## Fourth pass, 20 Dec 2026, 12:30–14:10 NZDT – Pātaka Whenua PDFs
- Downloads: a script run inside the Pātaka Whenua page (worker-timed, so it keeps going while the browser tools are disconnected) opened each document, pressed Download and closed it – 24 documents. The user then attached the PDFs.
- Pages actually read (as images; the PDFs' text layers are unusable): 1319776 p1 (Waimahana B), 1420403 p1 and 1285570 pp 1 and 5 (Te Pupuke P1C), 1516350 (Warawara), 1507436 pp 1–3 (Rarotonga), 1443819 (Paku file cover), 1443823 (Paku memorial 1879), 1282163 (Paku 3 owners), 1285019 (Paihia 1N3), 535990 (Okura – a cover sheet only).
- Not yet read: 1285573 (3 pp), 1285570 pp 2–4 and 6, 1420403 pp 2–3, 1506310, 1319776 p2, 1279686, 1279688, 1279690, 1444680, 1507434, 1282162, 1282164, 1579270, 1443829, 1443830, 1488266, 1285022 (3 pp).
- Results: Rarotonga A succession 1889 (Moengaroa Paraihe → Kaperiere Paraihe and siblings); Warawara – Wiremu Peri succeeded by Peri te Huhu 1882; Paku memorial and Paku 3 owner list of 1874 (Mereana Paraihi, Paraihe) – Paku raised to Confirmed; Paihia 1N3 owner list confirmed; Te Pupuke P1C lowered to Loose (no Tangata on the title); Waimahana B – the Mio Hamo owners are not Mio Arama Taniora.
- New spelling: Paraihe written in English as **Brass** ("Mereana Brass or Mary Brass", Paku 3, 1989). Search "Brass" as well as "Price".
- Totals now: 26 entries – 11 confirmed, 3 probable, 12 loose.

## Fifth pass, 20 Dec 2026, 13:45–14:40 NZDT
- Pātaka Whenua ownership search for **Brass** (near-match mode; the exact-match switch would not respond to the script this time): over 500 results in 11 pages, first page read. Brass family at Ahipara A27, A17, B2 – the same blocks as the Paraihe owners found earlier. Added as one loose entry. Pages 2–11, and searches for "Paraihi" and "Tipa", were not run.
- More PDF pages read: 1285022 p1, 1488266, 1579270, 1282164, 1282162, 1443829, 1443830, 1279686, 1279688, 1279690 p1, 1444680, 1507434, 1506310.
- Still unread: 1285573 (3 pp), 1285570 pp 2–4 and 6, 1420403 pp 2–3 (all Te Pupuke P1C, where no whānau name has appeared), 1285022 pp 2–3, 1279690 p2, 1319776 p2.
- Results: Paihia 1N3 is the Pawarenga church and cemetery reservation (gazetted 1984); Paku was on the Herekino River and became Crown land, Paku 3 is on Herekino Harbour; Rarotonga A went to the Crown (1897) and to W Vickers (1897–1912); the Warawara 1B partitions became European land in 1914–15; the Paku 3 "Paraihe" may be a Paraihe Tipa.
- Totals now: 27 entries – 11 confirmed, 3 probable, 13 loose.

## Sixth pass, 20 Dec 2026, 14:15–14:30 NZDT – re-read of the attached PDFs, name variants
- **PDFs re-read** (14 attached, 17 pages, all as images): 1279686, 1279690 pp 1–2, 1282162, 1282163, 1282164, 1285019, 1285022 pp 1–3, 1443819, 1443823, 1443829, 1443830, 1488266, 1516350, 1579270. The pages listed as unread in the fifth pass that were among them (1285022 pp 2–3, 1279690 p 2) hold valuation entries only – no owner or whānau names.
- **Corrections to earlier readings:**
  - Warawara 1516350: the deceased is **Reihana** Paraone (d. 1 Dec 1885), not "Rakana"; Wikitaha Poari's order is 27 Sep 1897.
  - Warawara 1279686: the Warawara 2 order is 27/9/97 (27 Sep 1897), not 27 Mar.
  - Paku 3 1282163: "78A/67" is the section the order was made under, not an order number. The minute book reference for the 2 Nov 1989 succession is **1 KH(S) 275** (bracket may be "(5)").
  - Paihia 1N3 1285022 p 1: the struck-through line reads "Formerly Paihia 1D14", not "1D1A" – check against the 1982 partition order.
  - Paku 3 consolidation sheet 1579270: heading "Hokianga" struck out, "Mangonui" written above; area typed 1a 2r; pencilled words after Aperahama ("Puh…/Puk…"), Karena ("Merahi"/"Marahi") and Paraihe (may be "Tipa") remain uncertain at 500 dpi.
- **Still unread** (not among the attachments): 1285573 (3 pp), 1285570 pp 2–4 and 6, 1420403 pp 2–3 (Te Pupuke P1C), 1319776 p 2 (Waimahana B).
- **Pātaka Whenua** – the exact-match switch works with a real click (it would not answer a scripted one). Searches then run by script in exact/contains mode. Open tab left on the search page, no document opened.

| # | Search | District | Result | Notes |
|---|---|---|---|---|
| 32 | Brass | Taitokerau | 40 rows | Replaces near-match pages 2–11. Ahipara A14, A17, A27, B2 as before. NEW: Ripeka Brass in Rotokakahi A3B1B1B (6 KT 127–131) – already in the DB as successor no. 29 to Matiu Wiripo; Logan Matthew Brass in Whakakoro E2B and Whakarawerua B (222 TTK 161–164); James Brass in Te Ti 3 (276 TTK 112–114); Mereana Paraihe in Kohatu-o-te-Haua 5 and 13 (53 WH 47–48). "Brass" also returns Andrew Paraihe and Mereana Paraihe – Brass is indexed as their other name |
| 33 | Brass | all | 203 rows / 43 owners | the other 163 rows are unrelated Brass / Brassey / Brassell owners elsewhere |
| 34 | Paraihi | Taitokerau; all | 0; 11 rows | other districts only, unrelated |
| 35 | Paraiha | Taitokerau | 0 | EMPTY |
| 36 | Tipa | Taitokerau | 174 rows (72 whole-word) | no Tipa in Paku, Herekino or Ahipara. Tipa Riki whānau in Paihia 1M3B, Pakanae 2X2C2 / 2AC, Whakarawerua B, Whakatere-Manawakaiaia B75; Hohepa / Hone / Pene Tipa at Omapere 1C + 1B and elsewhere |
| 37 | Price | Taitokerau | 58 rows / 19 owners | only Rangihamama X3A (Hemi Price beside Hori and Rewiri Paraihe); nothing in a whānau block |
| 38 | Taniora Rihare; Rihari Tanira; Daniel Richards | Taitokerau | 0 each | EMPTY |
| 39 | Richards | Taitokerau | 147 rows / 57 owners | Richards / Richardson families in Te Ti B3, Otangaroa 1A South, Whakarawerua B – no Taniora or Daniel; not followed |
| 40 | Atama | Taitokerau | 191 rows / 57 owners | whānau spelling in known Paihia, Rotokakahi, Panguru blocks; new partitions listed in the new entry |
| 41 | Arana | Taitokerau | 455 rows / 164 owners (44 whole-word) | Charlie Arana in Paihia 1D1E2 (known); otherwise Patarana, Kakarana, Arana Talbot etc. |
| 42 | Adams | Taitokerau | 442 rows / 100 owners | "Wiremu Arama (Adams)" in Te Ti B3 (Waitangi) Part; the eight Adams owners of Mangaiti 3B, Otangaroa 1C3B1, Taupo 23C, Waihapa 2B4B; the same and other Adams names in 24 partitions not in the DB – see the new entry |
| 43 | Wiremu Po; Piripo; Phillip | Taitokerau | 73; 49; 19 rows | namesakes only (Piripo Toi, Piripo Kemp) |
| 44 | Tangatu; Dog | Taitokerau | 0 each | EMPTY |
| 45 | Man | Taitokerau | capped (>500) | not usable |
| 46 | Honi | Taitokerau | 62 rows / 28 owners | Honihana, Honiana, Honi Ripia – no Hongi |
| 47 | Hohepa Riki | Taitokerau | 12 rows / 8 owners | known Paihia 1D blocks plus Paihia 1D13 and Maungapohatu North (new) |
| 48 | Kakarana | Taitokerau | 8 rows / 3 owners | Moengaroa Kakarana (Maungakawakawa 8A, Rangihamama X3A, Whirinaki 5E) – lead only; Rapata Kakarana is on the 1879 Paku title |

- **Database:** summaries of the Paihia 1N3, Warawara, Paku and Ahipara (Brass) entries extended; one entry added – *Adams, Atama, Arana and Riki names in partitions not yet in the database* (loose). No grades changed, no tupuna card edited.
- Not done: Kuri was run in the first pass (search 27) and not repeated; near-match (fuzzy) search for each variant; ownership schedules of the 24 new partitions; minutes 6 KT 127–131, 222 TTK 161–164 and 1 KH(S) 275.
- Totals now: 28 entries – 11 confirmed, 3 probable, 14 loose.

## Seventh pass, 20 Dec 2026, 14:45–16:00 NZDT – Hannah's land and the map layers
- **Check of "Hannah's land" before any change:** all 28 entries in `direct_line.json` were showing – 24 on the map (every block ID resolved to a boundary), and the four "left Hannah's direct line" entries in the list only, as designed. None of the blocks from this day's search were in it, because the list dated from 17 Dec and the search entries carried no tupuna attribution for the automatic "not yet assessed" list to pick up.
- **Added to Hannah's land (15 entries; 43 in all):**
  - Sold or no longer Māori land (11): Okura No. 2, Opuhiiti No. 1, Opuhiiti Nos 3, 4 and 5, Ohakiri, Tokatarakihi, Ohauhau (Hāre Hongi Hika); Putakiwi (Taniora Rihari); Warawara (Peri Paraihe); Rarotonga (Matiu Wiripo, Moengaroa Paraihe); Paikotare and Mokau No. 2 (Rihari Te Kuri – probable links, said so in each entry).
  - Possible succession / untraced (4): Awaroa No. 2 (Peri Paraihe, probable, untraced); Paihia 1N3 (Matiu Wirepo, owner of record of the Pawarenga church and urupā reservation); Te Ti (Waitangi) B3 and Papakauri A Māori Reservation (the "Wiremu Arama (Adams)" of the 1994 order, D024 – same footing as Rawhiti 2C).
  - Pins: Okura No. 2, Opuhiiti No. 1, Putakiwi, Warawara, Rarotonga and Awaroa No. 2 are pinned at their LINZ parcel outlines (approximate). Te Ti (Waitangi) B3 is drawn from block 29517.
  - Listed under "Not placed on the map": Opuhiiti Nos 3–5, Ohakiri, Tokatarakihi, Ohauhau, Paikotare, Mokau No. 2 (no boundary found), and Paihia 1N3 and Papakauri A (reservations – urupā are not mapped).
  - Tauaki (block 30487) added to the "remote" entry, so it is now drawn with Mangaiti 3B, Otangaroa 1C3B1 and Taupo 23C.
  - Not added: the loose links (Unuhia, Te Totara, Te Epakauri, Maungaemiemi, Paihia 2 and 3, Te Pupuke P1C, Waimahana B, Pukepoto 8B11B) and Paku (Mereana Paraihe is not in the direct line).
- **Tupuna records:** in the ten confirmed entries the names stated on the record are now attributed – Hāre Hongi Hika (T016) in Okura No. 2, Opuhiiti 1, Opuhiiti 3–5, Ohakiri, Tokatarakihi and Ohauhau; Taniora Rihari (T003) in Putakiwi; Matiu Wiripo (T010) in Paihia 1N3 and Rarotonga; Peri Paraihe (T021) in Warawara and (as Kaperiere Paraihe, 1889) Rarotonga; Moengaroa Paraihe (T147) in Rarotonga. "Likely" and "possible" names, and every name in the probable and loose entries, stay unattributed. No tupuna card was edited directly.
- **Blocks in the records layer:** block IDs attached to Paku (Paku No. 3, 31314), the Ahipara / Brass entry (A17, A27, B2) and 23 of the 24 partitions in the Adams / Atama / Arana / Riki entry. Te Totara was not attached: the only current block of that name (28758) is a different Te Totara.
- **Left alone:** the "wider whānau on current titles" layer – the Adams, Atama and Brass owners found today are not yet proved to be the same people as the whānau, and that layer leaves namesakes out. "Pokaka B, B2 and B2B" draws only Pokaka B2B and the church site; B and B2 are the parent titles, so nothing was added.

## Eighth pass, 20 Dec 2026, 16:40–17:00 NZDT – Maungaemiemi
- **Whānau kōrero recorded:** Maungaemiemi is the maunga of Tahaawai. Māori Maps says the same of Tahaawai marae (Pupuke valley) <https://maorimaps.com/node/12903>.
- **Reports already in the repo, not used in the earlier passes:** Horsley (#A57, p 29) places Maungaemiemi at the southern end of the Te Pupuke block; Harris (#E32) has Whare-rā (Hongi Hika's pā) on its eastern slopes, Pupuke pā and Pukekahikatoa on its foothills, Te Huia marae on its north-facing foothills opposite Tahawai, and the people of Mangaiti gathering there.
- **Entry re-assessed:** Maungaemiemi raised from Loose to **Probable**. It is a real, named place; the 1880 and 1882 claims by Arama te Puhi, Heremaia Te Ara and Wiremu Naihi were for the land around the maunga, later titled as Kaingapokeno and Mangaiti, where Arama Te Patara (T148, also recorded as Arama te Puhi) is an owner. The name stays unattributed. Outcome of the two claims still not found.
- **Layers:** added to Hannah's land as an untraced interest with an approximate pin (the summit is not in the map data; placed south of Tahaawai marae from the reports' description); a note "Maunga: Maungaemiemi" added to the Tahaawai hapū links of Hāre Hongi Hika (T016) and Wiremu Tangata (T006).
- Totals now: 28 entries – 11 confirmed, 4 probable, 13 loose. Hannah's land: 44 entries.

## Ninth pass, 20 Dec 2026, 16:50–17:10 NZDT – final check that every block found is in the database
- Every block named in the day's searches was checked against `documents.json`.
- Added to existing entries: 21 further Adams / Atama holdings in the whānau's block groups (Adams, Atama, Arana and Riki entry – now 45 blocks, 41 attached to a boundary); Warawara 2; Rarotonga B; Paihia 2A2B and Paihia 3B10A2; Kohatu-o-te-Haua No. 5 and 13.
- New entry *Leads looked at and not linked* (weak): 27 blocks that came up under a whānau name or spelling with nothing to connect the owner – Matakaraka, the Pene Wiripo, Te Onepu Hetaraka Taniora, Wharewaka, Whitinui Tane, Tipa Riki, Kakarana and Brass namesakes. 20 are attached to a boundary; the rest are listed by name.
- Not in the map at all: the Whangaroa Mokau parcels and the LINZ parcel Paku 11B (not located).
- Final totals: 29 whenua-search entries – 11 confirmed, 4 probable, 13 loose, 1 weak (leads). Hannah's land: 44 entries.
- Session ended here. Still to do another day: Te Pupuke P1C pages 1285573, 1285570 pp 2–4 and 6, 1420403 pp 2–3; Waimahana B 1319776 p 2; minutes 6 KT 127–131, 222 TTK 161–164, 1 KH(S) 275 and 3 WH(S) 8–19; the Northern minute books for the 1880 and 1882 Maungaemiemi claims; ownership schedules of the new partitions; a new GitHub token for the map so it can save.
