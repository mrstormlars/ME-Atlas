> [!WARNING]
> **AI-generated working record. Not reviewed by any medical or research expert. Not treatment advice. Not ME Atlas evidence.** Part of the exploration track (`explorations/`), kept apart from `cards/` and the website.

# Deep check of the top three kernels, 2026-12-04

Ruling: `docs/pm/DECISIONS.md` 2026-12-04, "Exploration track: depth before breadth". Before any further rounds, the three top-ranked kernels (`K-003a`, `K-005a`, `K-003b`) were checked for prior work. For each kernel a fresh agent was given only the kernel's text from `KERNELS.md` (not the lead file or its rationale) and searched PubMed, Europe PMC (including preprints, `SRC:PPR`) and the named cohort's or resource's own publications. Queries, dates and hit counts are recorded below. The searchers' statuses are used as given. All three are `stands`: no fetched record already does the test. `stands` means no prior test was found in these searches; it does not mean the kernel is correct or that the search was exhaustive. Briefs: [`K-003a.md`](K-003a.md), [`K-005a.md`](K-005a.md), [`K-003b.md`](K-003b.md).

Resource statements follow `registry/resources.yaml` only (`holds` values); anything narrower is "not stated in the registry; to be confirmed with the resource".

Statuses: `K-003a` stands; `K-005a` stands; `K-003b` stands.

## K-003a — `HLA-E*0103` enrichment in ME/CFS (named data source: DecodeME)

**Searcher:** fresh agent given only the K-003a kernel text.

### Queries

One PubMed query (`HLA-E*01:03[All Fields] OR "HLA-E*0103"[All Fields]`, 607,862 hits) was malformed (`*` read as a truncation wildcard) and was discarded, replaced by the Europe PMC phrase query in the table.

| Database | Exact query | Date run | Hits |
|---|---|---|---|
| PubMed (esummary/efetch) | `id=37426645` (identify the cited paper) | 2026-12-04 | 1 record |
| PubMed esearch | `HLA-E AND (chronic fatigue syndrome OR myalgic encephalomyelitis)` | 2026-12-04 | 0 |
| PubMed esearch | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab] OR ME/CFS[tiab]) AND (HLA[tiab] OR "human leukocyte antigen"[tiab] OR MHC[tiab])` | 2026-12-04 | 52 |
| PubMed esearch | `NKG2A AND (chronic fatigue syndrome OR myalgic encephalomyelitis)` | 2026-12-04 | 0 |
| PubMed esearch | `DecodeME` | 2026-12-04 | 16 |
| PubMed esearch | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab] OR ME/CFS[tiab]) AND (genome-wide association OR GWAS)` | 2026-12-04 | 34 |
| PubMed esearch | `"HLA-E"[tiab] AND (fatigue[tiab] OR "post-viral"[tiab] OR "post-infectious"[tiab] OR "long COVID"[tiab])` | 2026-12-04 | 4 |
| PubMed esearch | `DecodeME[All Fields] AND (HLA[All Fields] OR MHC[All Fields])` | 2026-12-04 | 0 |
| PubMed esearch | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab]) AND ("natural killer"[tiab] OR "NK cell"[tiab]) AND (genotype[tiab] OR allele[tiab] OR variant[tiab] OR polymorphism[tiab])` | 2026-12-04 | 7 |
| PubMed esearch | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab] OR "long COVID"[tiab]) AND ("LMP-1"[tiab] OR LMP1[tiab])` | 2026-12-04 | 2 (neither genetic) |
| PubMed esearch | `HLA-E*01:03[All Fields] OR "HLA-E*0103"[All Fields]` | 2026-12-04 | 607,862 — **malformed** (`*` read as truncation wildcard); discarded, replaced by the Europe PMC phrase query below |
| Europe PMC | `(HLA-E) AND ("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS")` (full-text net) | 2026-12-04 | 672 (top 25 read; no HLA-E typing study in ME/CFS) |
| Europe PMC | `TITLE_ABS:("HLA-E") AND TITLE_ABS:("chronic fatigue" OR "myalgic")` | 2026-12-04 | 0 |
| Europe PMC | `TITLE_ABS:("non-classical" OR "HLA-E" OR "HLA-G" OR "MICA") AND TITLE_ABS:("myalgic" OR "chronic fatigue syndrome")` | 2026-12-04 | 1 (irrelevant, family-member study design) |
| Europe PMC | `TITLE_ABS:"HLA-E" AND ("long COVID" OR "post-acute sequelae" OR "post-COVID")` | 2026-12-04 | 3 |
| Europe PMC | `("HLA-E*01:03" OR "HLA-E*0103") AND (fatigue OR "myalgic" OR "post-infect*")` | 2026-12-04 | 18 (no ME/CFS cohort) |
| Europe PMC | `"HLA-E" AND "DecodeME"` | 2026-12-04 | 0 |
| Europe PMC | `"DecodeME" AND ("HLA" OR "MHC" OR "major histocompatibility")` | 2026-12-04 | 19 |
| Europe PMC | `SRC:PPR AND ("HLA-E") AND ("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "long COVID")` | 2026-12-04 | 6 (no HLA-E genotyping in ME/CFS) |
| Europe PMC | `DecodeME` | 2026-12-04 | 160 (top 25 read, preprints included) |
| Europe PMC | `TITLE:"DecodeME" AND TITLE:"genome-wide"` | 2026-12-04 | 1 (preprint only) |
| Europe PMC | `TITLE_ABS:("HLA") AND TITLE_ABS:("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND (ASSOCIATION OR allele OR risk)` | 2026-12-04 | 24 |
| Europe PMC | `("myalgic encephalomyelitis" OR "ME/CFS") AND ("infectious mononucleosis" OR "Epstein-Barr") AND TITLE_ABS:(subgroup OR stratified OR "onset type")` | 2026-12-04 | 36 |
| Europe PMC | `("Epstein-Barr" OR EBV) AND TITLE_ABS:("myalgic encephalomyelitis" OR "chronic fatigue syndrome") AND TITLE_ABS:(genotype OR allele OR polymorphism OR genetic)` | 2026-12-04 | 46 |
| Europe PMC full text | `PMC11605371/fullTextXML` (read HLA-E result of MED 39610330) | 2026-12-04 | fetched |
| Europe PMC full text | `PMC13235158/fullTextXML` (read MHC passage of MED 42015188) | 2026-12-04 | fetched |
| Europe PMC full text | `PPR1065126/fullTextXML` (DecodeME GWAS preprint) | 2026-12-04 | HTTP 500, no OA full text |

### Cohort's own publications searched (DecodeME)

Searches: PubMed `DecodeME` (16), PubMed `DecodeME[All Fields] AND (HLA[All Fields] OR MHC[All Fields])` (0), Europe PMC `DecodeME` (160, top 25 read, preprints included), `"DecodeME" AND ("HLA" OR "MHC" OR "major histocompatibility")` (19), `TITLE:"DecodeME" AND TITLE:"genome-wide"` (1, preprint only).

| Record | Year | HLA/MHC result |
|---|---|---|
| Preprint doi 10.1101/2025.08.06.25333109 (Europe PMC PPR1065126), "Initial findings from the DecodeME genome-wide association study of myalgic encephalomyelitis/chronic fatigue syndrome" | 2025 | Eight genome-wide significant loci; no HLA/MHC locus or HLA imputation in the abstract. No open full text (HTTP 500), so whether the full text has any HLA-E analysis is `TODO: verify`. No journal version found in PubMed. |
| PMID 42015188 | 2026 | Partly. 29% of double-refined signatures (6,404 of 22,411; 187 SNPs) map to the extended MHC at 6p22.1; full text names HLA-A, HLA-F and HLA-G; "HLA-E", "NKG2" and "Epstein" appear 0 times. The authors treat the region as a linkage-disequilibrium confounder and remove it before computing their score. |
| PMID 37881452 | 2023 | Typing by infection at onset (questionnaire); no genetics. |
| PMID 35854226 | 2022 | Recruitment methods; no results. |
| Preprint "Cluster analysis of ME/CFS symptoms in DecodeME reveals two subgroups and a link to onset type" (Europe PMC PPR1263910) | 2026 | Symptom clusters versus onset type; no HLA. |
| Preprint doi 10.21203/rs.3.rs-9702020/v1 (Europe PMC PPR1208352), DecodeME and Million Veteran Program meta-analysis | 2026 | Enrichment of brain and synaptic gene sets; no HLA-E or MHC result in the abstract. |
| Preprint doi 10.64898/2026.09.09.26362115 (Europe PMC PPR1319214), "Seven replicated genomic associations of myalgic encephalomyelitis (ME/CFS): a biobank study" | 2026 | UK Biobank and All of Us, not DecodeME genotypes; no HLA/MHC. |

No record found in PubMed, Europe PMC or Europe PMC preprints announces, registers or reports an HLA-E or NKG2A genotyping analysis in DecodeME or any other ME/CFS cohort.

### Relevant records


- PMID 37426645 — Inhibitory NKG2A+ and absent activating NKG2C+ NK cell responses are associated with the development of EBV+ lymphomas. (2023). The kernel's premise: in 63 EBV-positive lymphoma patients versus 192 EBV-reactivating controls, `HLA-E*0103/0103` was over-represented and, with the LMP-1 peptide GGDPHLPTL, inhibited NKG2A-positive NK cells. No ME/CFS content.
- PMID 39610330 — Association Between NK Cell Genetic Variants and the Development of Long COVID Associated- and Prepandemic Small Fiber Neuropathy. (2024). The only record found with the same genotyping in a post-COVID cohort: `HLA-E` (`*0101`/`*0103`) in 50 long COVID patients with new small-fibre dysfunction, 27 prepandemic small-fibre neuropathy patients and 320 controls. Distribution similar across groups. Not ME/CFS, no EBV-onset stratification.
- PMID 41283666 — Herpesvirus-host interactions in neurological diseases: the immunogenetic role of HLA-E. (2025). Review of HLA-E in herpesvirus-associated neurological disease; abstract names Alzheimer's disease and multiple sclerosis, not ME/CFS.
- PMID 34403736 — Fine mapping of the major histocompatibility complex (MHC) in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) suggests involvement of both HLA class I and class II loci. (2021). Oslo MHC fine mapping, 427 patients and 480 controls. HLA-E not among the typed or discussed loci.
- PMID 32210306 — Human Leukocyte Antigen alleles associated with Myalgic Encephalomyelitis/Chronic Fatigue Syndrome (ME/CFS). (2020). Oslo high-resolution typing of six classical loci, 426 patients and 4,511 controls. HLA-E not typed.
- PMID 40897283 — Killer cell immunoglobulin-like receptor (KIR) alleles suggested to be associated with myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS). (2025). KIR typing, 418 patients and 473 controls; HLA class I used only as KIR ligands. Not HLA-E/NKG2A.
- PMID 41136524 — HLA and pathogens in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) and other post-infection conditions. (2025). In silico binding of four ME/CFS-associated classical alleles to herpesvirus antigens. No HLA-E, no genotyping.
- PMID 35854226 — DecodeME: community recruitment for a large genetics study of myalgic encephalomyelitis / chronic fatigue syndrome. (2022). DecodeME recruitment methods; no results.
- PMID 37881452 — Typing myalgic encephalomyelitis by infection at onset: A DecodeME study. (2023). DecodeME typing by infection at onset (questionnaire); no genetics.

### Status: `stands`

1. No ME/CFS study has typed HLA-E (PubMed `HLA-E AND (chronic fatigue syndrome OR myalgic encephalomyelitis)` 0 hits; Europe PMC title/abstract query 0 hits; the 672-hit full-text net surfaced no genotyping study).
2. No NK-receptor-ligand study in ME/CFS covers this axis (`NKG2A` AND ME/CFS: 0 hits).
3. No DecodeME output reports an HLA-E or EBV-onset-stratified genetic analysis.

Caveats carried into the brief: a same-assay null in a small long COVID small-fibre cohort (PMID 39610330); the extended MHC is already a signal in DecodeME and a hit near HLA-E would need care about linkage with classical class I alleles (PMID 42015188); whether DecodeME data can separate `HLA-E*01:01` from `*01:03` is not stated in the registry and is `TODO: verify` with the resource.

## K-005a — `C4A`/`C4B`/HERV structural alleles in ME/CFS MHC data (named sources: DecodeME, Oslo MHC dataset)

**Searcher:** fresh agent given only the K-005a kernel text.

### Queries

| Database | Query | Date | Hits |
|---|---|---|---|
| PubMed | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab] OR ME/CFS[tiab]) AND (C4A[tiab] OR C4B[tiab] OR "complement C4"[tiab] OR "complement component 4"[tiab])` | 2026-12-04 | 7 |
| PubMed | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab]) AND ("MHC class III"[tiab] OR "copy number"[tiab])` | 2026-12-04 | 8 |
| PubMed | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab]) AND (HLA[tiab] OR "major histocompatibility"[tiab] OR MHC[tiab])` | 2026-12-04 | 50 |
| PubMed | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab]) AND (DecodeME[tiab] OR "genome-wide association"[tiab] OR GWAS[tiab])` | 2026-12-04 | 26 |
| PubMed | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab]) AND (genetic*[tiab]) AND (sex-stratified[tiab] OR "sex-specific"[tiab] OR "sex differences"[tiab])` | 2026-12-04 | 2 |
| PubMed | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab]) AND (Lande A[au] OR Fluge O[au] OR Viken MK[au] OR Lie BA[au])` | 2026-12-04 | 32 |
| PubMed | `Hajdarevic R[au] OR Viken MK[au] AND ("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR ME/CFS)` | 2026-12-04 | 7 |
| PubMed | `("chronic fatigue syndrome"[tiab] OR "myalgic encephalomyelitis"[tiab]) AND (complement[tiab]) AND (genetic*[tiab] OR polymorphism*[tiab] OR allele*[tiab])` | 2026-12-04 | 3 |
| PubMed | `("long COVID"[tiab] OR "post-COVID"[tiab] OR PASC[tiab]) AND (C4A[tiab] OR C4B[tiab] OR "C4 copy number"[tiab]) AND (copy[tiab] OR genetic*[tiab] OR allele*[tiab])` | 2026-12-04 | 0 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND (C4A OR C4B OR "complement C4" OR "complement component 4")` (full text incl.) | 2026-12-04 | 112 (full-text mentions; abstract-restricted version below) |
| Europe PMC | `(ABSTRACT:"chronic fatigue syndrome" OR ABSTRACT:"myalgic encephalomyelitis" OR TITLE:"ME/CFS") AND (ABSTRACT:"C4A" OR ABSTRACT:"C4B" OR ABSTRACT:"complement C4" OR ABSTRACT:"complement component 4")` | 2026-12-04 | 8 |
| Europe PMC | same + ` AND SRC:PPR` | 2026-12-04 | 1 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("MHC class III" OR "C4 copy number")` | 2026-12-04 | 1 |
| Europe PMC | same + ` AND SRC:PPR` | 2026-12-04 | 0 |
| Europe PMC | `(DecodeME OR "chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("C4A" AND "C4B") AND ("copy number" OR "MHC")` | 2026-12-04 | 7 (none ME/CFS genetics) |
| Europe PMC | same + ` AND SRC:PPR` | 2026-12-04 | 0 |
| Europe PMC | `("myalgic encephalomyelitis" OR "chronic fatigue syndrome") AND ("C4AL" OR "C4BS" OR "C4 long" OR "HERV-K(C4)" OR "C4 structural")` | 2026-12-04 | 0 |
| Europe PMC | same + ` AND SRC:PPR` | 2026-12-04 | 0 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND (HLA OR "major histocompatibility") AND (association OR allele)` | 2026-12-04 | 812 (full text; title/abstract version below) |
| Europe PMC | `(TITLE:"chronic fatigue syndrome" OR TITLE:"myalgic encephalomyelitis" OR TITLE:"ME/CFS") AND (ABSTRACT:"HLA" OR ABSTRACT:"MHC" OR ABSTRACT:"major histocompatibility")` | 2026-12-04 | 45 |
| Europe PMC | HLA/association query + ` AND SRC:PPR` | 2026-12-04 | 12 |
| Europe PMC | `(DecodeME) AND ("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS")` | 2026-12-04 | 40 |
| Europe PMC | same + ` AND SRC:PPR` | 2026-12-04 | 12 |
| Europe PMC | `(DecodeME) AND ("HLA" OR "MHC" OR "C4A" OR "complement component 4")` | 2026-12-04 | 18 |
| Europe PMC | same + ` AND SRC:PPR` | 2026-12-04 | 0 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("HLA-C*07:04" OR "HLA-DQB1*03:03" OR "HLA-B*57:01" OR "C*07:04" OR "DQB1*03:03")` | 2026-12-04 | 16 |
| Europe PMC | same + ` AND SRC:PPR` | 2026-12-04 | 0 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND (GWAS OR "genome-wide") AND (sex OR female)` | 2026-12-04 | 485 (full text) |
| Europe PMC | same + ` AND SRC:PPR` | 2026-12-04 | 15 |
| medRxiv (full text) | JATS XML of doi 10.1101/2025.08.06.25333109, grepped for HLA, MHC, C4A, C4B, complement, class III, 07:04, 03:03, 57:01 | 2026-12-04 | see below |

### Cohort's own publications searched (DecodeME; Oslo group)

- DecodeME publications found: PMID 35854226 (recruitment), PMID 37881452 (infection at onset), preprint doi 10.1101/2025.08.06.25333109 (initial GWAS), preprint doi 10.64898/2026.06.29.26356818 (symptom clusters), PMID 42015188 (combinatorial analysis), preprint doi 10.21203/rs.3.rs-9702020/v1 (meta-analysis with Million Veteran Program), preprint doi 10.64898/2026.06.08.26355171 (genetic overlap with IBS and psychiatric traits). Only the GWAS preprint reports MHC results (HLA allele imputation; `HLA-DQA1*05:01`). None reports C4 or class III results.
- Oslo group publications found: PMIDs 32210306, 34403736, 35318112, 35821115, 40897283. None reports C4 copy number, C4 long/short form or class III conditioning.

### Relevant records


- PMID 32210306 — Human Leukocyte Antigen alleles associated with Myalgic Encephalomyelitis/Chronic Fatigue Syndrome (ME/CFS). (2020). HLA-C*07:04 (OR 2.1) and DQB1*03:03 (OR 1.5) in 426 Norwegian CCC patients versus 4,511 controls. No C4.
- PMID 34403736 — Fine mapping of the major histocompatibility complex (MHC) in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) suggests involvement of both HLA class I and class II loci. (2021). The named Oslo MHC dataset; abstract mentions no C4 or class III analysis. Full text not open access in Europe PMC; whether the supplement touches class III SNPs or C4 is `TODO: verify`.
- PMID 35318112 — Genetic association study in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) identifies several potential risk loci. (2022). Oslo genome-wide study; no genome-wide significant locus. No C4.
- PMID 35821115 — No replication of previously reported association with genetic variants in the T cell receptor alpha (TRA) locus for myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS). (2022). T cell receptor alpha locus replication; null. No C4.
- PMID 40897283 — Killer cell immunoglobulin-like receptor (KIR) alleles suggested to be associated with myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS). (2025). KIR allele sequencing; no C4.
- PMID 41683992 — Genetic Insights into Circulating Complement Proteins in Myalgic Encephalomyelitis/Chronic Fatigue Syndrome: A Potential Inflammatory Subgroup. (2026). Plasma complement protein pQTLs in 50 ME/CFS versus 121 non-fatigued; not C4 copy number and not MHC-conditioned.
- PMID 26116897 — Pathway-focused genetic evaluation of immune and inflammation related genes with chronic fatigue syndrome. (2015). Same 50/121 sample; complement SNPs including `CFB` (in MHC class III) and `CFH`. Not C4 copy number.
- PMID 41136524 — HLA and pathogens in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) and other post-infection conditions. (2025). In silico binding of C*07:04 and DQB1*03:03 (risk) and B*08:01 and DPB1*02:01 (protective) to herpesvirus antigens. No genotype data, no C4.
- PMID 42015188 — Identification of novel reproducible combinatorial genetic risk factors for myalgic encephalomyelitis in the DecodeME patient cohort and commonalities with long COVID. (2026). Combinatorial SNP signatures in DecodeME versus UK Biobank; abstract gives no MHC/C4 result.
- Preprint doi 10.1101/2025.08.06.25333109 (Europe PMC PPR1065126), "Initial findings from the DecodeME genome-wide association study of myalgic encephalomyelitis/chronic fatigue syndrome" (2025): up to 15,579 cases versus 259,909 UK Biobank controls; eight loci including chr6p22.2 (extended MHC, not class III). HLA alleles imputed with HLA*IMP:02, cases imputed separately from controls; `HLA-DQA1*05:01` genome-wide significant. Full text has no C4A/C4B, complement or class III analysis and no mention of `HLA-C*07:04`, `HLA-DQB1*03:03` or `HLA-B*57:01`.

Plasma complement C4a protein studies measure a split product after exercise, not gene copy number, and are not this test.

### Status: `stands`

No fetched record imputes or measures C4A/C4B copy number, C4 long/short (HERV-K(C4)) structural alleles or predicted C4A/C4B expression in any ME/CFS cohort, and none conditions an MHC class III signal on `HLA-C*07:04`, `HLA-DQB1*03:03` or `HLA-B*57:01`. No preprint or record announces such an analysis.

Caveats carried into the brief:
1. DecodeME imputed HLA alleles in cases separately from controls, and its authors say joint imputation is needed; any C4 imputation there needs joint case-control imputation.
2. The fetched DecodeME text does not report `HLA-C*07:04` or `HLA-DQB1*03:03` as associated; whether they were tested is `TODO: verify` (Table S7).
3. `HLA-B*57:01`: no fetched ME/CFS record reports it. Its source in the kernel is `TODO: verify`; the brief does not rely on it.
4. The Oslo dataset is small (427 and 480) for structural-allele imputation, and its full text was not available to check.

## K-003b — NK killing of HLA-E-loaded targets with anti-NKG2A blockade (named resources: UK ME/CFS Biobank, AusME Registry and Biobank, searchMECFS)

**Searcher:** fresh agent given only the K-003b kernel text. ClinicalTrials.gov API v2 was also searched.

### Queries

| Database | Query | Date | Hits |
|---|---|---|---|
| PubMed | `(NKG2A OR KLRC1 OR "CD94" OR "HLA-E") AND ("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS")` | 2026-12-04 | 2 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("natural killer" OR "NK cell") AND (cytotox* OR degranulation OR CD107a OR lysis)` | 2026-12-04 | 72 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("NK cell" OR "natural killer") AND (blockade OR "blocking antibody" OR receptor)` | 2026-12-04 | 47 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("UK ME/CFS Biobank" OR "ME/CFS Biobank" OR biobank)` | 2026-12-04 | 48 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND (dUTPase)` | 2026-12-04 | 15 |
| PubMed | `("long COVID" OR "post-acute sequelae" OR PASC) AND (NKG2A OR "HLA-E" OR KLRC1)` | 2026-12-04 | 2 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND (K562 OR "target cell")` | 2026-12-04 | 12 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND cytomegalovirus AND ("NK cell" OR "natural killer")` | 2026-12-04 | 3 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("HLA-E" OR "HLA class Ib")` | 2026-12-04 | 0 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("Epstein-Barr" OR EBV) AND ("NK cell" OR "natural killer")` | 2026-12-04 | 14 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("searchMECFS" OR "AusME" OR "National Centre for Neuroimmunology")` | 2026-12-04 | 98 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND (KIR OR "killer cell immunoglobulin" OR NKG2 OR "NKG2D" OR "CD94")` | 2026-12-04 | 7 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND (CD107a OR degranulation)` | 2026-12-04 | 15 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("721.221" OR "MHC-E" OR monalizumab OR "anti-NKG2A")` | 2026-12-04 | 0 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND HLA AND (allele OR genotype OR polymorphism)` | 2026-12-04 | 21 |
| PubMed | `"HLA-E" AND (NK OR "natural killer") AND (NKG2A) AND (degranulation OR cytotoxicity OR lysis) AND (fatigue OR "ME/CFS")` | 2026-12-04 | 0 |
| PubMed | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND (NKG2A OR "KLRC1")` | 2026-12-04 | 0 |
| PubMed | `("long COVID" OR PASC OR "post COVID") AND ("natural killer" OR "NK cell") AND (NKG2A OR "HLA-E" OR exhaustion) AND (cytotox* OR degranulation)` | 2026-12-04 | 5 |
| PubMed | `("UK ME/CFS Biobank") AND ("natural killer" OR "NK cell")` | 2026-12-04 | 1 |
| PubMed | `("myalgic encephalomyelitis" OR "chronic fatigue syndrome") AND ("adaptive NK" OR "NKG2C" OR "memory-like NK")` | 2026-12-04 | 2 |
| Europe PMC | `(NKG2A OR KLRC1 OR "HLA-E") AND ("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS")` | 2026-12-04 | 55 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 2 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS") AND ("NK cell" OR "natural killer") AND (degranulation OR CD107a OR cytotoxicity)` | 2026-12-04 | 516 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 10 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS") AND dUTPase` | 2026-12-04 | 72 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 4 |
| Europe PMC | `("long COVID" OR PASC) AND (NKG2A OR "HLA-E") AND ("NK cell" OR "natural killer")` | 2026-12-04 | 113 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 8 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS") AND "HLA-E"` | 2026-12-04 | 29 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 1 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS") AND ("UK ME/CFS Biobank")` | 2026-12-04 | 48 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 4 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS") AND (NKG2A OR KLRC1)` | 2026-12-04 | 35 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 1 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS") AND ("721.221" OR "MHC-E" OR "anti-NKG2A" OR monalizumab)` | 2026-12-04 | 6 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 0 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS") AND CD107a` | 2026-12-04 | 67 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 3 |
| Europe PMC | `("chronic fatigue syndrome" OR "myalgic encephalomyelitis" OR "ME/CFS") AND (dUTPase AND ("NK cell" OR "natural killer"))` | 2026-12-04 | 38 |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 0 |
| Europe PMC | `("ME/CFS" OR "myalgic encephalomyelitis") AND ("HLA-E*01:03" OR "HLA-E 0103" OR "HLA-E*0103")` | 2026-12-04 | 1 (an unrelated EBV editorial) |
| Europe PMC | same + `AND SRC:"PPR"` | 2026-12-04 | 0 |
| ClinicalTrials.gov v2 | `NKG2A chronic fatigue` | 2026-12-04 | 1 unrelated record (nutrition/microbiome) |
| ClinicalTrials.gov v2 | `HLA-E chronic fatigue syndrome` | 2026-12-04 | 1 unrelated record (Basel Long COVID cohort) |
| ClinicalTrials.gov v2 | `natural killer myalgic encephalomyelitis` | 2026-12-04 | 0 |

### Resources' own publications searched

Rows above that name the resources: PubMed `... AND ("UK ME/CFS Biobank" OR "ME/CFS Biobank" OR biobank)` (48), `... AND ("searchMECFS" OR "AusME" OR "National Centre for Neuroimmunology")` (98), `("UK ME/CFS Biobank") AND ("natural killer" OR "NK cell")` (1); Europe PMC `... AND ("UK ME/CFS Biobank")` (48; 4 preprints). Titles and abstracts of plausibly relevant hits were read; no record using HLA-E-loaded targets, an anti-NKG2A antibody, `HLA-E` genotyping or `KLRC1` expression in ME/CFS was found.

### Relevant records


- PMID 26381393 — Pilot Study of Natural Killer Cells in Chronic Fatigue Syndrome/Myalgic Encephalomyelitis and Multiple Sclerosis. (2016). Flow-cytometry NK receptor phenotype (including CD94) in 14 CFS/ME, 9 MS and 19 controls; no functional assay against HLA-E targets.
- PMID 26370228 — Longitudinal analysis of immune abnormalities in varying severities of Chronic Fatigue Syndrome/Myalgic Encephalomyelitis patients. (2015). Longitudinal flow phenotyping (NKG2D, KIR2DL2/DL3, CD94 on gamma-delta T cells); phenotype only.
- PMID 29867995 — Association of T and NK Cell Phenotype With the Diagnosis of Myalgic Encephalomyelitis/Chronic Fatigue Syndrome (ME/CFS). (2018). T/NK phenotype in 76 CCC-2010 ME/CFS versus 73 controls; NKG2C lower; no NKG2A/HLA-E functional work.
- PMID 40897283 — Killer cell immunoglobulin-like receptor (KIR) alleles suggested to be associated with myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS). (2025). KIR allele typing; no KLRC1/HLA-E typing, no functional assay.
- PMID 32210306 — Human Leukocyte Antigen alleles associated with Myalgic Encephalomyelitis/Chronic Fatigue Syndrome (ME/CFS). (2020). Classical HLA typing; HLA-E not typed.
- PMID 34403736 — Fine mapping of the major histocompatibility complex (MHC) in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) suggests involvement of both HLA class I and class II loci. (2021). MHC fine mapping; no HLA-E allele analysis reported.
- PMID 41136524 — HLA and pathogens in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) and other post-infection conditions. (2025). In silico binding; no HLA-E, no NK assay.
- PMID 39483457 — Meta-analysis of natural killer cell cytotoxicity in myalgic encephalomyelitis/chronic fatigue syndrome. (2024). Meta-analysis of 28 papers and 55 effector:target data points: cytotoxicity about half of control level (Hedges' g 0.96, 0.75-1.18). The assays pooled are K562-type, not HLA-E-loaded targets.
- PMID 28694809 — Unperturbed Cytotoxic Lymphocyte Phenotype and Function in Myalgic Encephalomyelitis/Chronic Fatigue Syndrome Patients. (2017). 48 patients in two cohorts: granule content, exocytosis and target-cell killing; no reproducible patient/control difference.
- PMID 37013608 — Natural killer cytotoxicity in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS): a multi-site clinical assessment of ME/CFS (MCAM) sub-study. (2023). 174 ME/CFS versus 86 healthy controls, shipped-sample assay; no significant difference (p = 0.79).
- PMID 28303641 — Myalgic encephalomyelitis/chronic fatigue syndrome and gulf war illness patients exhibit increased humoral responses to the herpesviruses-encoded dUTPase: Implications in disease pathophysiology. (2017). Anti-EBV/HHV-6 dUTPase IgG in ME/CFS and Gulf War illness sera (title and abstract only); never joined to an NK assay.
- PMID 41451845 — Chronic Reactivation of Persistent Human Herpesviruses EBV, HHV-6 and VZV and Heightened Anti-dUTPase IgG Antibodies Are a Recurrent Hallmark in Post-Infectious ME/CFS and is Associated With Fatigue. (2026). Anti-dUTPase IgG and herpesvirus reactivation in post-infectious ME/CFS; no NK cytotoxicity against HLA-E targets.
- PMID 29587879 — Rituximab impedes natural killer cell function in Chronic Fatigue Syndrome/Myalgic Encephalomyelitis patients: A pilot in vitro investigation. (2018). Closest in vitro perturbation of ME/CFS NK function found; antibody/ADCC-related, not receptor blockade against HLA-E-loaded targets.
- PMID 33777500 — Antibody-Dependent Cell-mediated Cytotoxicity (ADCC) in Familial Myalgic Encephalomyelitis/Chronic Fatigue Syndrome (ME/CFS). (2020). ADCC in familial ME/CFS; a non-K562 readout but not an HLA-E/NKG2A design.
- PMID 33819446 — Evaluation of natural killer cell assay performance on shipped blood specimens. (2021). Bears on whether shipped samples can support an NK assay; only the title and year were fetched, so its findings are `TODO: verify`.

### Status: `stands`

No fetched record does, or announces, a patient-versus-control ex vivo NK degranulation/lysis assay against HLA-E-loaded versus HLA-E-negative targets with an anti-NKG2A interaction term, CMV matching and stratification by anti-dUTPase IgG and `HLA-E` genotype. Each ingredient exists separately in ME/CFS, but no record joins them. Decisive negatives: PubMed `(NKG2A OR KLRC1)` AND ME/CFS 0 hits; `("721.221" OR "MHC-E" OR monalizumab OR "anti-NKG2A")` AND ME/CFS 0 hits; `("HLA-E" OR "HLA class Ib")` AND ME/CFS 0 hits; ClinicalTrials.gov: no relevant record.

Caveats carried into the brief:
1. K562-based NK cytotoxicity is not an established group difference (PMID 39483457 versus PMIDs 37013608 and 28694809).
2. Whether biobank or registry cells (cryopreserved or shipped) can support a fresh degranulation assay is open (PMID 33819446).

## Preprints and DOI-only records (`not PubMed`)

| DOI | Europe PMC id | Title | Year | Source |
|---|---|---|---|---|
| 10.1101/2025.08.06.25333109 | PPR1065126 | Initial findings from the DecodeME genome-wide association study of myalgic encephalomyelitis/chronic fatigue syndrome | 2025 | not PubMed; preprint, not peer reviewed |
| 10.21203/rs.3.rs-9702020/v1 | PPR1208352 | Biological Insights from Genome-Wide Association Studies and Whole Genome Sequencing of Myalgic Encephalomyelitis/Chronic Fatigue Syndrome | 2026 | not PubMed; preprint, not peer reviewed |
| 10.64898/2026.09.09.26362115 | PPR1319214 | Seven replicated genomic associations of myalgic encephalomyelitis (ME/CFS): a biobank study | 2026 | not PubMed; preprint, not peer reviewed |
| 10.64898/2026.06.29.26356818 | PPR1263910 | Cluster analysis of ME/CFS symptoms in DecodeME reveals two subgroups and a link to onset type | 2026 | not PubMed; preprint, not peer reviewed |
| 10.64898/2026.06.08.26355171 | PPR1250636 | Global and local genetic overlap among ME/CFS, irritable bowel syndrome and psychiatric traits: a hypothesis-generating analysis | 2026 | not PubMed; preprint, not peer reviewed |

## Mechanical PMID check

Every PMID that appears in `explorations/briefs/` (the three briefs and this file) was fetched from PubMed into a scratch cache outside the repository (`data/cache/` was not written), then title and year were read back from each cached record and compared with the text stated here and in the briefs. Titles are compared with `me_atlas.citations.normalise_title` (case, whitespace, trailing period); years are compared exactly. No PMID was checked only by an agent reading it.

Commands (run from the repository root, scratch directory `<scratch>` outside the repo):

```
uv run python -m me_atlas.pubmed fetch --ids <the 25 PMIDs below> --cache-dir <scratch>/pmid-check
uv run python -c "from pathlib import Path; from me_atlas.pubmed import RawCache; from me_atlas.citations import normalise_title; c = RawCache(Path('<scratch>/pmid-check')); r = c.read_record('<pmid>'); print(r.title, r.year, normalise_title(r.title))"
```

A one-off script calling these same functions was run over every PMID, comparing the fetched title and year with the stated ones (the stated text was parsed from the files, not retyped). Result: 25 of 25 rows match (25 distinct PMIDs). One first-pass mismatch (PMID 37426645: the brief wrote the title with `(+)` where PubMed has `+`) was corrected from the fetched record and the check rerun.

| PMID | Title as stated | Year as stated | Result |
|---|---|---|---|
| 26116897 | Pathway-focused genetic evaluation of immune and inflammation related genes with chronic fatigue syndrome. | 2015 | match |
| 26370228 | Longitudinal analysis of immune abnormalities in varying severities of Chronic Fatigue Syndrome/Myalgic Encephalomyelitis patients. | 2015 | match |
| 26381393 | Pilot Study of Natural Killer Cells in Chronic Fatigue Syndrome/Myalgic Encephalomyelitis and Multiple Sclerosis. | 2016 | match |
| 28303641 | Myalgic encephalomyelitis/chronic fatigue syndrome and gulf war illness patients exhibit increased humoral responses to the herpesviruses-encoded dUTPase: Implications in disease pathophysiology. | 2017 | match |
| 28694809 | Unperturbed Cytotoxic Lymphocyte Phenotype and Function in Myalgic Encephalomyelitis/Chronic Fatigue Syndrome Patients. | 2017 | match |
| 29587879 | Rituximab impedes natural killer cell function in Chronic Fatigue Syndrome/Myalgic Encephalomyelitis patients: A pilot in vitro investigation. | 2018 | match |
| 29867995 | Association of T and NK Cell Phenotype With the Diagnosis of Myalgic Encephalomyelitis/Chronic Fatigue Syndrome (ME/CFS). | 2018 | match |
| 32210306 | Human Leukocyte Antigen alleles associated with Myalgic Encephalomyelitis/Chronic Fatigue Syndrome (ME/CFS). | 2020 | match |
| 33777500 | Antibody-Dependent Cell-mediated Cytotoxicity (ADCC) in Familial Myalgic Encephalomyelitis/Chronic Fatigue Syndrome (ME/CFS). | 2020 | match |
| 33819446 | Evaluation of natural killer cell assay performance on shipped blood specimens. | 2021 | match |
| 34403736 | Fine mapping of the major histocompatibility complex (MHC) in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) suggests involvement of both HLA class I and class II loci. | 2021 | match |
| 35318112 | Genetic association study in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) identifies several potential risk loci. | 2022 | match |
| 35821115 | No replication of previously reported association with genetic variants in the T cell receptor alpha (TRA) locus for myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS). | 2022 | match |
| 35854226 | DecodeME: community recruitment for a large genetics study of myalgic encephalomyelitis / chronic fatigue syndrome. | 2022 | match |
| 37013608 | Natural killer cytotoxicity in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS): a multi-site clinical assessment of ME/CFS (MCAM) sub-study. | 2023 | match |
| 37426645 | Inhibitory NKG2A+ and absent activating NKG2C+ NK cell responses are associated with the development of EBV+ lymphomas. | 2023 | match |
| 37881452 | Typing myalgic encephalomyelitis by infection at onset: A DecodeME study. | 2023 | match |
| 39483457 | Meta-analysis of natural killer cell cytotoxicity in myalgic encephalomyelitis/chronic fatigue syndrome. | 2024 | match |
| 39610330 | Association Between NK Cell Genetic Variants and the Development of Long COVID Associated- and Prepandemic Small Fiber Neuropathy. | 2024 | match |
| 40897283 | Killer cell immunoglobulin-like receptor (KIR) alleles suggested to be associated with myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS). | 2025 | match |
| 41136524 | HLA and pathogens in myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS) and other post-infection conditions. | 2025 | match |
| 41283666 | Herpesvirus-host interactions in neurological diseases: the immunogenetic role of HLA-E. | 2025 | match |
| 41451845 | Chronic Reactivation of Persistent Human Herpesviruses EBV, HHV-6 and VZV and Heightened Anti-dUTPase IgG Antibodies Are a Recurrent Hallmark in Post-Infectious ME/CFS and is Associated With Fatigue. | 2026 | match |
| 41683992 | Genetic Insights into Circulating Complement Proteins in Myalgic Encephalomyelitis/Chronic Fatigue Syndrome: A Potential Inflammatory Subgroup. | 2026 | match |
| 42015188 | Identification of novel reproducible combinatorial genetic risk factors for myalgic encephalomyelitis in the DecodeME patient cohort and commonalities with long COVID. | 2026 | match |
