# Transcription notes: Pātaka Whenua records

These are the working notes for reading and attributing the Māori Land Court records indexed in `docs/data/documents.json`. The PDFs themselves stay in the whānau Drive folder.

## How a record is read

1. Each indexed record is downloaded from the Drive folder and its pages are rendered as images. Handwritten pages are read by eye, because OCR is useless on handwriting.
2. The record is written back to `documents.json`:
   - title, record date, court and judge, minute-book reference and page count
   - a plain-English summary
   - every name that matters, with role, sex, age and shares
3. **Status** shows how much has been read:
   - `indexed`: not read yet
   - `partly transcribed`: the key entries are read, but faded or long schedules are not complete
   - `transcribed`: read in full
4. **Attribution.** Each name is linked to a tupuna (`tupuna_id`) with a confidence level:
   - `confirmed`: the record itself establishes it
   - `likely`: strong match, small gap
   - `possible`: a name match only
5. **Weak links.** A record is marked weak when it reached the database only through a common name or a shared block name. Its title then starts with "⚠ Weak link —" and its `link_strength` field says why.
6. **Privacy.** Successors after 1960 who are not already in the database are counted, not named.
7. **Discrepancies.** Where two sources disagree, the conflict goes in the register (`discrepancies.json`, shown in the Sources tab) with both sides and a working view.

## Proposed corrections

Proposed corrections are **not applied** to the records. Each one is kept as a *research note* on the tupuna's card (`research_notes` in `tupuna.json`) and shows in a highlighted box on that card. It is also included in every export:

- the Tupuna CSV, in its `research_notes` column
- `Tupuna_Research_Note.csv`
- the workbook sheets *Tupuna* and *Tupuna_Research_Note*

A correction is applied to the record only after Ged approves it.

## Hannah's direct lines

`docs/data/direct_line.json` defines the subject (Hannah Margaret Arama, recorded as Hannah Margaret Adams, T069) and her two lines:

- through Wiremu Arama Taniora (T001)
- through Rirena Rihari Matiu (T901)

The ancestors in each line are worked out from the parent links between tupuna cards.

The file also records the land assessment for each block. This is written by hand from the records, not computed, because what happened to an interest (succession, sale, exchange, a whānau arrangement) has to be read from the orders. The assessment is indicative only: entitlement is decided by the Māori Land Court.

The 1980–81 whānau arrangement is central to that assessment. Minute book 11 AT 354 (20 Nov 1980) records that Betty (Erihapeti) took her father Wiremu's land interests alone, and that the other children took their mother Rirena's under her will. So Hannah's share in Wiremu's own blocks went to Betty in 1981. Her interests come down through Rirena (via Makura) and through Peti Wiremu Tangata (via Makura).

## Discrepancies opened during transcription

| ID | Subject | Status |
|---|---|---|
| D032 | Himi Taniora vs Taniora Rihari | substantially settled |
| D033 | Arama te Puhi's death: 1895 or 1898 | open |
| D034 | Horiana Motio's death: 1898 or 1915 (two sources each way) | open |
| D035 | Tura Wiremu Tangata's death: 14 May 1905 (Omaunu 1B) vs "31 Dec 1910" (Pokaka A) | open |
| D036 | Arama Taniora's death: 1915 (BDM) vs "1920" on the 1932 schedules | working view: 1915 |
| D037 | Pio and Rirena Amuketi's death dates | open |
