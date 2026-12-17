# Single Ventricle Fibroblasts — Project Card

> Cell Painting of patient-derived cardiac fibroblasts to define a morphological signature of fibroblast activation in single ventricle heart failure and to screen small molecules for compounds that reverse it.
> A secondary question is whether left and right ventricle fibroblasts differ.
> Images are acquired on a Revvity Opera Phenix confocal high-content imager and exported by Harmony software (file schema HarmonyV7; software version TBD).
> Status: pilot (assay optimization); see section 8.

## 1. Overview

| Field                | Value                                                                                                                                                                                          |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Project name         | From Cellular Signature to Novel Therapeutics: A High-Throughput Screening Approach for Single Ventricle Fibroblast Activation and Expansion                                                   |
| Status               | pilot                                                                                                                                                                                          |
| Data classification  | TBD (treated as non-open until confirmed)                                                                                                                                                      |
| PI                   | Anastacia Garcia                                                                                                                                                                               |
| Related repositories | [`WayScience/single-ventricle-fibroblasts`](https://github.com/WayScience/single-ventricle-fibroblasts) (this repository)                                                                      |
| Related publications | None yet from this project. Prior method work: [Cell Painting and machine learning distinguish fibroblasts from nonfailing and failing human hearts](https://pubmed.ncbi.nlm.nih.gov/40258050) |
| Funding              | [Additional Ventures](https://additionalventures.org) Single Ventricle Research Fund                                                                                                           |
| Last updated         | 2026-12-16                                                                                                                                                                                     |

Data classification governs what this card itself may say.
Sample identifiers are kept in the platemap file rather than in this card.

## 2. Design

- Hypothesis / question: Do fibroblasts from failing single ventricle hearts have a different phenotypic (Cell Painting) profile than non-failing controls?
  Secondary: do left ventricle (LV) and right ventricle (RV) fibroblasts differ?
  In the pilot this can be tested in adult non-failing samples only, because the pediatric samples are right ventricle only.
  Working hypothesis: fibroblasts from failing single ventricle hearts have a quantifiable morphological signature, and small molecules can shift it toward the healthy state.
  Basis: [Cell Painting and machine learning distinguished fibroblasts from nonfailing and failing human hearts (Circulation, 2025)](https://pubmed.ncbi.nlm.nih.gov/40258050).
- Aims: (1) refine and validate the Cell Painting morphological signature of failing single ventricle fibroblasts; (2) screen small molecules for compounds that revert it.
- Disease / condition studied: single ventricle ([univentricular heart (MONDO:0015451)](https://ontobee.org/ontology/MONDO?iri=http://purl.obolibrary.org/obo/MONDO_0015451)) with [systolic heart failure (MONDO:0006993)](https://ontobee.org/ontology/MONDO?iri=http://purl.obolibrary.org/obo/MONDO_0006993), compared against stable single ventricle and non-failing donor controls.
- Experimental design (arms, perturbations/treatments, replicates):
  - Arms: failing single ventricle (systolic heart failure and Fontan failure), stable single ventricle, and non-failing donors.
  - Treatments: a compound screen of about 10,000 compounds (approved-drug repurposing library and diversity sets) at 10 µM for 48 h, in duplicate.
  - Replicates: screening in duplicate.
- Positive/negative controls: non-failing donors are the comparison group.
  Planned for screening plates: a positive control (TGFβ stimulation) and negative controls (DMSO or a TGFβ inhibitor) on every plate, for normalization to local plate controls.
- Plating/seeding conditions, if varied: 384-well [microtiter plates (OBI:0000192)](https://ontobee.org/ontology/OBI?iri=http://purl.obolibrary.org/obo/OBI_0000192) ([Revvity PhenoPlate 384-well](https://resources.revvity.com/pdfs/Technical_Data_Sheet_PhenoPlate-384.pdf); catalog number TBD).
  Seeding density is selected in the pilot by comparing segmentation quality (single-cell quality control) and replicate consistency (correlation between replicate wells) across the densities.
- Plate / batch layout: platemaps and plate barcode tables are stored in [`metadata/`](metadata/), with one subfolder per dataset (`pilot/` for the pilot, `production/` for later plates).
  Screening plate layouts are TBD.
- Timepoints: cells are cultured in serum starvation medium before fixation.
  The starvation time (24 h or 48 h) is selected in the pilot with the same measures.
  Each plate's time point is recorded in the barcode table ([`metadata/pilot/barcode_platemap.csv`](metadata/pilot/barcode_platemap.csv)).
- Sample size: initial validation with 8 patient samples per group (failing, stable single ventricle, non-failing donor); the screen uses 6 selected failing single ventricle lines.
- Data waves/batches: the pilot is the first wave (section 8).
  Later: initial validation, then the compound screen.

## 3. Biological material

### 3.1 Patients / subjects

| Field                             | Value                                                                                                                   |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Patient/subject count             | Initial validation: 8 per group (failing, stable single ventricle, non-failing donor); pilot cohort in section 8.1      |
| Source / cohort                   | Garcia lab cardiac fibroblast collection, isolated from explanted ventricular myocardium                                |
| Demographics (age, sex)           | N/A (pediatric vs. adult only)                                                                                          |
| Diagnosis / disease subtype       | Single ventricle with systolic heart failure or Fontan failure; stable single ventricle; non-failing donors             |
| Single ventricle subtype          | TBD (for example hypoplastic left heart syndrome or double inlet left ventricle, and which ventricle is underdeveloped) |
| IRB / ethics approval             | Specimens come from IRB-approved institutional biobanks; protocol details TBD                                           |
| De-identification / consent notes | De-identified data; consent notes TBD                                                                                   |
| Patient metadata file (location)  | TBD                                                                                                                     |

### 3.2 Cell types

| Field                                                              | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cell type(s) / line(s)                                             | Human ([NCBITaxon:9606](http://purl.obolibrary.org/obo/NCBITaxon_9606)) [cardiac fibroblasts (CL:0002548)](https://ontobee.org/ontology/CL?iri=http://purl.obolibrary.org/obo/CL_0002548) from the [right ventricle (UBERON:0002080)](https://ontobee.org/ontology/UBERON?iri=http://purl.obolibrary.org/obo/UBERON_0002080) and [left ventricle (UBERON:0002084)](https://ontobee.org/ontology/UBERON?iri=http://purl.obolibrary.org/obo/UBERON_0002084) |
| Tissue of origin                                                   | [Heart (UBERON:0000948)](https://ontobee.org/ontology/UBERON?iri=http://purl.obolibrary.org/obo/UBERON_0000948), ventricle                                                                                                                                                                                                                                                                                                                                |
| Primary vs. immortalized                                           | Primary, patient-derived                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Genetic background / perturbation (e.g. CRISPR, isogenic)          | N/A — no genetic perturbation                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Control cell line(s) (e.g. a reference line imaged on every plate) | N/A — controls are the non-failing donor samples                                                                                                                                                                                                                                                                                                                                                                                                          |

Culture: complete growth medium, then serum starvation medium (recipe TBD).

In the pilot, the five pediatric lines are from patients with systolic heart failure, and the adult lines (three subjects, right and left ventricle) are non-heart-failure controls (section 8.1).
Heart failure status of each line is TBD in the patient metadata file.

### 3.3 Disease and treatments

#### Disease / condition

| Field                              | Value                                                                                                                                                                                                                                                                                                                                      |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Disease / condition                | Single ventricle heart disease ([univentricular heart (MONDO:0015451)](https://ontobee.org/ontology/MONDO?iri=http://purl.obolibrary.org/obo/MONDO_0015451)) with [systolic heart failure (MONDO:0006993)](https://ontobee.org/ontology/MONDO?iri=http://purl.obolibrary.org/obo/MONDO_0006993), pediatric                                 |
| Model system / relevance notes     | Patient-derived primary cardiac fibroblasts; focus is [fibroblast activation (GO:0072537)](https://ontobee.org/ontology/GO?iri=http://purl.obolibrary.org/obo/GO_0072537) and expansion; the related tissue phenotype is [myocardial fibrosis (HP:0001685)](https://ontobee.org/ontology/HP?iri=http://purl.obolibrary.org/obo/HP_0001685) |
| Stage / severity                   | Groups: systolic heart failure, Fontan failure, stable single ventricle and non-failing donors                                                                                                                                                                                                                                             |
| Diagnosis / pathology confirmation | TBD (systolic failure is the inclusion criterion)                                                                                                                                                                                                                                                                                          |
| Source (reference or metadata)     | [Cellular and transcriptional landscape of human hypoplastic left heart syndrome (Lavine et al. 2025, preprint)](https://doi.org/10.21203/rs.3.rs-6689087/v1)                                                                                                                                                                              |

#### Treatments

Planned screen: about 10,000 compounds at 10 µM for 48 h, followed by secondary functional assays on hits.
Compound lists and plate layouts are TBD.

## 4. Assay

### 4.1 Stains / channels

| Channel name       | Stain / dye / antibody                                                                            | Target                       | Channel code (image filename suffix or instrument channel ID) |
| ------------------ | ------------------------------------------------------------------------------------------------- | ---------------------------- | ------------------------------------------------------------- |
| Hoechst 33342      | PhenoVue Hoechst 33342 ([CHEBI:51232](http://purl.obolibrary.org/obo/CHEBI_51232))                | DNA (nucleus)                | `ch08`                                                        |
| Concanavalin A     | PhenoVue Fluor 488 - Concanavalin A ([CHEBI:232423](http://purl.obolibrary.org/obo/CHEBI_232423)) | Endoplasmic reticulum        | `ch03`                                                        |
| Nucleic acid stain | PhenoVue 512 nucleic acid stain                                                                   | Nucleoli and cytoplasmic RNA | `ch05`                                                        |
| WGA                | PhenoVue Fluor 555 - WGA ([MeSH:D014909](https://meshb.nlm.nih.gov/record/ui?ui=D014909))         | Golgi and plasma membrane    | `ch07`                                                        |
| Phalloidin         | PhenoVue Fluor 568 - Phalloidin ([CHEBI:8040](http://purl.obolibrary.org/obo/CHEBI_8040))         | F-actin                      | `ch06`                                                        |
| Mitochondria       | PhenoVue 641 Mito Stain                                                                           | Mitochondria                 | `ch04`                                                        |
| Brightfield lower  | Brightfield (transmitted light)                                                                   | Cell morphology              | `ch01`                                                        |
| Brightfield upper  | Brightfield (transmitted light)                                                                   | Cell morphology              | `ch02`                                                        |

Cell Painting ([Bray et al. 2016](https://doi.org/10.1038/nprot.2016.105)) with the [Revvity PhenoVue Cell Painting JUMP kit](https://resources.revvity.com/pdfs/prd-phenovue-cell-painting-jump-kit-1x384-well-plate.pdf) (part number PING21 for one 384-well plate).
The stain identifiers above are ChEBI or MeSH terms for the dye class; the 512 nucleic acid and 641 mitochondrial stains are proprietary and have no public identifier.
The 555 and 568 stains share one excitation and emission setting, and the 488 and 512 stains share an excitation line.

- Assay protocol reference (link or doc): [Cell Painting protocol (Bray et al. 2016)](https://doi.org/10.1038/nprot.2016.105) and the JUMP kit instructions; lab SOP TBD
- Fixation method: 4% methanol-free paraformaldehyde.
  The mitochondrial stain is applied to live cells for 30 minutes before fixation.
  After fixation, plates are washed twice in PBS, stained for 30 minutes at room temperature protected from light, washed, and stored in HBSS.
  Plates are imaged within 24 hours of fixing and staining.

## 5. Imaging

| Field                                                       | Value                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Microscope / instrument(s)                                  | Revvity Opera Phenix Plus ([RRID:SCR_021100](https://scicrunch.org/resolver/RRID:SCR_021100)), [confocal microscope (OBI:0001079)](https://ontobee.org/ontology/OBI?iri=http://purl.obolibrary.org/obo/OBI_0001079), confocal mode |
| Instrument software                                         | Harmony (acquisition file schema HarmonyV7; software version TBD)                                                                                                                                                                  |
| Objective / magnification (e.g. `20x`, `60x/1.35 NA oil`)   | `20x/1.0 NA water`                                                                                                                                                                                                                 |
| Image format (e.g. `.tiff`, `.czi`, `.nd2`)                 | `.tiff` (one file per field, plane and channel)                                                                                                                                                                                    |
| Bit depth (e.g. `16-bit`)                                   | `16-bit`                                                                                                                                                                                                                           |
| Image dimensions (e.g. `(Z, Y, X)` or pixel width x height) | 1080 x 1080 pixels (2 x 2 binning), 0.59 µm/pixel                                                                                                                                                                                  |
| Channels per site                                           | 8 (6 fluorescence, 2 brightfield)                                                                                                                                                                                                  |
| Sites / fields of view (FOVs) per well                      | 9 (3 x 3 grid, 2% overlap)                                                                                                                                                                                                         |
| Exposure                                                    | Fluorescence: 20 ms for every channel; brightfield: 200 ms                                                                                                                                                                         |
| Excitation / emission                                       | 405 / 435-480 nm (DNA); 488 / 500-530 nm (ConA); 488 / 515-550 nm (nucleic acid); 561 / 570-630 nm (WGA and phalloidin); 640 / 650-760 nm (mitochondria)                                                                           |
| Z-planes                                                    | Fluorescence: 3 (at -9.0, -8.2 and -7.4 µm). Brightfield: 2 images per field at different z offsets (lower and upper, about 14.5 µm apart)                                                                                         |

## 6. Data

| Field                            | Value                                                                                                                                                                                                                                                       |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Raw data location                | Shared project folder on CU School of Medicine Isilon storage: `\\data.ucdenver.pvt\dept\SOM\CARD\CARD\AvSingleventricleScreen` (Windows) or `smb://data.ucdenver.pvt/dept/SOM/CARD/CARD/AvSingleventricleScreen` (macOS); images are under `hs/` (see 6.1) |
| Processed data location          | N/A — no processed data yet                                                                                                                                                                                                                                 |
| Data access / restrictions       | Access-controlled; all project members have modify access                                                                                                                                                                                                   |
| Data use agreement / DUA on file | TBD                                                                                                                                                                                                                                                         |
| Approx. size                     | See 8.2 for the pilot dataset                                                                                                                                                                                                                               |
| Pipeline / processing repo(s)    | N/A — none yet                                                                                                                                                                                                                                              |

### 6.1 Image storage structure

- Images are exported by the imager software (Harmony; file schema HarmonyV7, software version TBD) with one measurement folder per plate, named by a unique ID.
  The folders are under `hs/` in the shared project folder.
- Each measurement folder holds `images/`, `index/`, `assaylayout/`, `flatfieldcorrection/`, and acquisition metadata files (an XML file plus a keyword text file).
- `images/` has one subfolder per well (`r<row>c<column>`, such as `r08c04`), with every image of that well as a file inside it.
- Image files are named `r<row>c<column>f<field>p<plane>-ch<channel>t01.tiff`.
  Row, column, field, plane and channel numbers are zero-padded to two digits.
  The time index is always `t01` (single timepoint).
- The plane number in the file name is an index within the acquisition and not a shared z-level across channels.
  Fluorescence channels use planes 1 to 3 for their 3 z-positions.
  Brightfield channels (`ch01`, `ch02`) are stored under plane 3 only.
- `images/` also has an image index (`index.xml` and `image.index.txt`) listing every image with its stage position and timestamp, and a SQLite file of per-image statistics.
- Flatfield profiles (per-channel polynomial illumination models) are stored in `flatfieldcorrection/` and in `index.xml`.
  The keyword file lists "Advanced" flatfield correction (correction version 3.0) as available.
  Whether the stored images are already flatfield-corrected is TBD (see 9.1).
- Each z-plane is exported as its own image, and no projected images are exported.
  Fluorescence channels have 3 z-planes per field.
  The projection method for analysis is TBD (see 9.1).
- The assay layout, which holds the platemap (sample, ventricle and cells per well), is stored in `assaylayout/`.
- Images of a well are at `hs/<folder>/images/<well>/`, the assay layout at `hs/<folder>/assaylayout/`, and the image index at `hs/<folder>/images/index.xml`.

| Characteristic        | Value                                                         |
| --------------------- | ------------------------------------------------------------- |
| Images per field      | 20 (6 fluorescence channels x 3 z-planes, plus 2 brightfield) |
| File size             | about 2.3 MB per image                                        |
| Pixel type            | 16-bit unsigned grayscale, 1080 x 1080 pixels                 |
| Compression           | mixed across the image files (some LZW-compressed, some not)  |
| Integrity information | a per-file checksum is recorded in the image index            |

## 7. Contacts & provenance

| Role                | Name                                                                                                                                                       |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PI                  | Anastacia Garcia                                                                                                                                           |
| Project lead        | TBD                                                                                                                                                        |
| Co-investigators    | Timothy McKinsey (cardiac fibroblast biology), Gregory Way (image-based profiling), Daniel LaBarbera (shared resource director, high-throughput screening) |
| Data analyst(s)     | Jenna Tomkinson, Dave Bunten                                                                                                                               |
| Other collaborators | Praveen Ramaswamy (samples), Qiong Zhou (plating and staining), Hector Esquer (imaging)                                                                    |

## 8. Pilot dataset

The pilot is a first validation run to choose the seeding density and starvation time for the Cell Painting assay.
It supports aim 1.

### 8.1 Design and samples

- Samples: 11 fibroblast preparations from 8 subjects.
  Five are pediatric single ventricle patients with systolic heart failure (RV), and three are adult non-heart-failure controls (RV and LV each).
  Cells are passage 2, one vial per sample.
- No treatments and no control wells.
- Seeding densities: 750, 1,500, 2,500 and 4,000 cells/well in 384-well plates.
- Timepoints: 24 h and 48 h in starvation medium.
  Cells are plated on day 0, switched to starvation medium on day 2, and fixed on day 3 (24 h) or day 4 (48 h).
- Replicates: 3 replicate plates per timepoint (6 plates in total); up to 8 replicate wells per seeding density per sample per plate.
- Plate layout: identical on all 6 plates, not randomized.
  Each sample and ventricle combination fills one column (repeated in the same column of the other plate half), and seeding density changes in 4-row bands.
  Columns 12 and 24 are empty.
- Platemap: [`metadata/pilot/platemap.csv`](metadata/pilot/platemap.csv) (one layout, identical for all plates) with sample ID, ventricle and seeding density in separate columns, plus a combined `condition` column (sample, ventricle and density) that CytoDxRx reads.
  [`metadata/pilot/barcode_platemap.csv`](metadata/pilot/barcode_platemap.csv) links each plate to the platemap and records its time point (hours) and replicate.
- Wells imaged: 336 per plate, 2,016 in total.

![Pilot plate layout: sample, ventricle and seeding density for each well of the 384-well plate](metadata/pilot/platemap.png)

The figure shows the one layout shared by all 6 pilot plates.
It is produced in two steps by the `svf` package ([`src/svf/`](src/svf/)), run through [poethepoet](https://poethepoet.natn.io) tasks defined in [`pyproject.toml`](pyproject.toml) (the environment is managed with [uv](https://docs.astral.sh/uv/)):

1. `uv run poe build-platemap <hs folder>` runs [`svf.build_platemap`](src/svf/build_platemap.py).
   It reads the per-well "Cell Type" and "Cell Count" layers from each plate's assay layout on the shared project folder, splits the cell type into sample ID and ventricle, checks that all 6 plates are identical, and writes [`platemap.csv`](metadata/pilot/platemap.csv) and [`barcode_platemap.csv`](metadata/pilot/barcode_platemap.csv) to `metadata/pilot/`.
2. `uv run poe plot-platemap` runs [`svf.plot_platemap`](src/svf/plot_platemap.py).
   It draws `platemap.csv` as a 16 x 24 grid, colored by sample, by ventricle and by seeding density (empty wells are grey), and writes `metadata/pilot/platemap.png`.
   Other platemap columns can be drawn instead.

Run `uv run poe` to list the tasks.

### 8.2 Data

| Characteristic         | Value                                                                                         |
| ---------------------- | --------------------------------------------------------------------------------------------- |
| Approx. size           | ~363K image files, ~774 GB                                                                    |
| Files per plate        | about 60,480 (336 wells x 9 fields x 20 images)                                               |
| Size per plate         | about 129 GB                                                                                  |
| Wells imaged per plate | 336 of 384 (columns 12 and 24 are not imaged)                                                 |
| Missing images         | 20 files: field 4 of well I07 on 24 h plate 2 (a gap that occasionally happens on the Phenix) |

| Plate (as named in the acquisition metadata)              | Folder under `hs/`                     | Image files |
| --------------------------------------------------------- | -------------------------------------- | ----------- |
| 20261119 2D CellPainting Garcia 24h P1 Reimage 2x Overlap | `f9c14a1b-9230-47da-b278-4b9f253aa56a` | 60,480      |
| 20261119 2D CellPainting Garcia 24h P2                    | `b8b3f293-3650-47e3-aafb-8f6444d0facc` | 60,460      |
| 20261119 2D CellPainting Garcia 24h P3                    | `2a7a899f-9902-4fc0-b279-ddbe6233fa86` | 60,480      |
| 20261120 2D CellPainting Garcia 48h P1                    | `8e20f82c-91fa-4504-b055-a22e5cfa094e` | 60,480      |
| 20261120 2D CellPainting Garcia 48h P2                    | `8b139ee6-9b85-4a4d-810e-b5e7c26d7690` | 60,480      |
| 20261120 2D CellPainting Garcia 48h P3                    | `b7ea5a3d-6484-4d1b-8259-8b6e799837a3` | 60,480      |

Example: `hs/b8b3f293-3650-47e3-aafb-8f6444d0facc/images/r08c04/`.

### 8.3 Open questions

Priority and contact follow the scale in section 9.

- **Plate layout is not randomized.**
  Every plate has the same layout, with sample and ventricle tied to column and seeding density tied to row block.
  Position effects cannot be separated from biology for most artifacts.
  Is a randomized layout planned for the screening plates?
  Matters for: position-effect correction and replicate independence.
  Priority: High.
  Best asked of: data analysts and the image-based profiling co-investigator.
- **Passage and protocol followed.**
  The pilot used passage 2 cells (one vial per sample), while the planned assay uses passage 3.
  Passage can change fibroblast morphology and activation, so the seeding density and starvation time chosen at passage 2 may not hold at passage 3.
  What is the reason for using passage 2 in the pilot, and will the choice be checked at passage 3?
  Were starvation and staining otherwise done as described?
  Matters for: whether the pilot results carry over to the screen.
  Priority: High.
  Best asked of: plating and staining team and the PI.
- **24 h plate 1 re-image.**
  This plate's name says "Reimage 2x Overlap".
  The re-imaged plate is expected to be the version to analyze, as in earlier projects.
  Why was it re-imaged, what differs from the other plates, and is the original acquisition kept?
  Matters for: whether plate 1 can be pooled with its replicates.
  Priority: Medium.
  Best asked of: imaging core.
- **No control wells.**
  The pilot plates have no vehicle or positive control wells, although screening plates are planned to have them.
  Was a vehicle used in the starvation medium?
  Matters for: plate scaling and comparing pilot plates with later treated plates.
  Priority: Medium.
  Best asked of: plating and staining team.
- **Plate names.**
  The barcode table uses the plate names from the acquisition metadata, which are long descriptions with spaces (for example "... 24h P1") rather than a barcode.
  Future plates should use a single-word barcode without spaces (underscores are fine).
  Matters for: joining profiles to the platemap and file naming.
  Priority: Medium.
  Best asked of: imaging core.
- **Handling the confounded layout.**
  How should the first analysis treat position effects that cannot be separated from sample, ventricle or density?
  [CytoDxRx](https://github.com/WayScience/CytoDxRx) reports which technical artifacts a plate design can separate from biology.
  Options include reporting them as not identifiable, correcting only cell-count effects, or adding controls in the next wave.
  Matters for: what the first pilot report can claim.
  Priority: Medium.
  Best asked of: data analysts and the image-based profiling co-investigator.
- **Missing wells.**
  Two preparations are each missing one of the four densities (one at 750 and one at 1,500 cells per well).
  Every other preparation and density has 8 replicate wells, and the missing conditions leave 16 blank wells in total.
  Is this intended, for example from limited cell numbers?
  Matters for: replicate counts per condition.
  Priority: Low.
  Best asked of: plating and staining team.

### 8.4 Task list

- [x] Receive pilot dataset
- [ ] Select seeding density
- [ ] Select timepoint

## 9. Open questions

Questions that still need an answer.
When one is answered, put the answer in the section it belongs to and delete the question here.
Each question has a priority and a suggested contact group, and questions are ordered by priority within each group.
High means the question blocks the analysis or the design of the screen.
Medium means it changes how results are interpreted or compared.
Low means it is housekeeping and can wait.
The pilot questions in section 8.3 use the same scale.

### 9.1 Imaging

- **Flatfield correction.**
  The acquisition metadata lists "Advanced" flatfield correction as available, which does not say whether it was applied.
  Are the stored images already flatfield-corrected, or only accompanied by flatfield profiles?
  Matters for: whether illumination correction is needed in the pipeline.
  Priority: High.
  Best asked of: imaging core.
- **Shared excitation channels.**
  The 555 and 568 stains are imaged with the same excitation and emission settings, and the 488 and 512 stains share an excitation line.
  In one field, the two 555/568 images correlate at 0.99 and the two 488 images at 0.97.
  Are these separate images, or is the second largely a duplicate or bleed-through of the first?
  If the instrument cannot separate these channels, options are to drop the cytoplasmic RNA (nucleic acid) stain, as in an earlier cardiac fibroblast project, or to merge the plasma membrane and Golgi stain with F-actin, as in the standard Cell Painting assay.
  The choice depends on the project's goals.
  Matters for: whether WGA and phalloidin (and ConA and nucleic acid) features are independent.
  Priority: High.
  Best asked of: imaging core (what the instrument can separate), then the PI and the image-based profiling co-investigator (which stains to keep).
- **Brightfield z-planes.**
  Each field has two brightfield images (lower and upper, about 14.5 µm apart) and none at the fluorescence focal height.
  Three brightfield z-planes (one in focus, one above, one below) were requested for phase contrast deconvolution and virtual staining, and three slices are expected.
  What the lower and upper offsets are relative to is TBD.
  Were they acquired differently than requested, or is the in-focus plane missing from the export?
  Matters for: virtual staining.
  Priority: Medium.
  Best asked of: imaging core.
- **Z-projection.**
  Each fluorescence channel has 3 z-planes per field and none are projected in the export.
  How should the planes be combined for feature extraction?
  Matters for: comparing features across studies.
  Priority: Medium.
  Best asked of: data analysts, with the imaging core for the export options.
- **Exposure settings.**
  The acquisition metadata records 20 ms for every fluorescence channel.
  The protocol lists 40 ms for DNA and mitochondria.
  Which is correct?
  Matters for: comparing intensity features against the protocol and other runs.
  Priority: Medium.
  Best asked of: imaging core.
- **Digital phase contrast.**
  The acquisition protocol name mentions DPC, but no DPC channel is in the exported files.
  Was it computed but not exported, or never acquired?
  Matters for: virtual staining and brightfield analysis.
  Priority: Low.
  Best asked of: imaging core.
- **Instrument model.**
  The acquisition metadata names the instrument as Opera Phenix, and the protocol names it Opera Phenix Plus.
  Which model was used?
  Matters for: the instrument identifier and objective and optics specifications.
  Priority: Low.
  Best asked of: imaging core.
- **Mixed compression.**
  Within a single field, some image TIFF files are LZW-compressed and some are not.
  Is that expected from the export?
  Matters for: readers and storage planning.
  Priority: Low.
  Best asked of: imaging core.

### 9.2 Experimental design

- **Control population.**
  The pilot controls are called adult non-heart-failure donors.
  Do any have single ventricle disease, or are all biventricular?
  Matters for: what the comparison group represents.
  Priority: High.
  Best asked of: sample provider and the PI.
- **Single ventricle subtype and ventricle sampled.**
  The subtype (for example hypoplastic left heart syndrome or double inlet left ventricle), the underdeveloped ventricle and the ventricle sampled are not recorded per patient.
  Should future plates record them?
  Matters for: whether the ventricle comparison can be interpreted.
  Priority: High.
  Best asked of: sample provider.
- **Ventricle comparison.**
  Pediatric samples are right ventricle only, so left versus right ventricle can be tested in adult samples only.
  Is that the intended scope of the secondary question?
  Matters for: analysis plan and claims.
  Priority: Medium.
  Best asked of: PI.
- **Pilot sample metadata.**
  Age group, heart failure status and subtype are not in the platemap, and no patient metadata file exists yet.
  Should the metadata be added for the optimization, and in which file?
  Matters for: choosing density and time point per group.
  Priority: Medium.
  Best asked of: PI and data analysts.
- **Controls across groups.**
  Positive and negative controls are planned for every screening plate.
  Are they applied to both failing and non-failing lines?
  Matters for: normalization across groups.
  Priority: Medium.
  Best asked of: PI and the plating and staining team.
- **Starvation and staining details.**
  The starvation medium recipe, staining dilutions and actual fixation times are not recorded.
  Matters for: the project card and reproducibility.
  Priority: Low.
  Best asked of: plating and staining team.

### 9.3 Data and governance

- **Data classification, IRB and DUA.**
  None are recorded.
  Matters for: what can be shared or published, and whether the card can say more.
  Priority: High.
  Best asked of: PI.
- **Consent and patient metadata.**
  Samples are de-identified.
  Who holds the key, and which clinical variables (age, sex, diagnosis detail) can be used in analysis?
  Matters for: covariates and the patient metadata file.
  Priority: High.
  Best asked of: PI and sample provider.
- **Canonical raw data copy.**
  Images exist on the imaging core's server and on the shared project folder.
  Which is canonical, and will the other be kept?
  Matters for: backup, provenance and pipeline inputs.
  Priority: Medium.
  Best asked of: imaging core and PI.
