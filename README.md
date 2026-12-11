# Paired training outcomes in colorectal cancer organoids

**Drug-matched versus other-drug training for RNA-based ranking of colorectal cancer organoid sensitivity: a paired cross-centre study**

Yi Yu, Fan Liu, Yiyuan Hu and Henglin Zhang · v9

Oslo organoids from 52 donors supplied the RNA profiles and drug responses used to train the models. We applied both scores to each external donor and compared their Spearman correlations with the same measured sensitivity. The repository contains analysis-ready inputs, donor scores, reference results, scripts and figure code for the comparisons in STRATEGIC (34 donors), Mannheim (11 donors) and five further series. See [RIGHTS.md](RIGHTS.md) for source credits, accessions, transformations and conditions of reuse.

## Version history

Version 9 clarifies where the supplementary materials report estimates and where the archive provides finite bootstrap counts. The manuscript materials also clarify the citation for the proliferation genes and the drug in the STRATEGIC donor-omission highlight. All numerical inputs, model weights, statistical analysis code and result tables are identical to those in the [v8 archive](https://doi.org/10.5281/zenodo.25083661).

Version 8 renumbered the manuscript’s supplementary tables S1–S5. These correspond, in order, to tables S2–S6 in the [v7 archive](https://doi.org/10.5281/zenodo.25061437). Numerical inputs, model weights, statistical programs and result tables are identical across the two versions. The Mannheim and primary analysis ZIPs are byte-identical to v7. Supplementary figures, tables A–E in the S1 Appendix and cited studies’ table numbers retain their original labels.

## Reproduce the comparisons

Download and extract this repository, install the numerical dependencies and run the following from its top directory. Python 3.11 or later, NumPy and pandas are required. The output directory must be new or empty.

```sh
python -m pip install -r requirements.txt
python reproduce.py results
```

The script refits the Oslo models, evaluates the paired STRATEGIC comparisons, runs the Mannheim analysis and its probe sensitivity check, verifies the six series–drug comparisons against their stored score kernels, and runs the three lapatinib sensitivity analyses. Its output includes primary correlations, matrix and patient-level predictions, paired bootstrap intervals, deletion estimates, individual-drug comparator results and 52 Oslo refits for each external cohort. The distributed input ZIPs are read locally. File and numerical checks are built into the workflow.

For the additional series, the optional command below also reconstructs the score kernels' results directly from the original prepared expression and drug data and compares endpoint ranks and predictions against this release. Download the original v6 record, extract its inner archive named `CRC_organoid_source_data_and_code_v6.zip`, and supply that file. The v6 release also provides source extraction notes, the independent implementation of the primary model and the supporting Oslo passage and molecular analyses. [Historical v6 release](https://doi.org/10.5281/zenodo.24710218)

```sh
python reproduce.py results_full --full-v6 CRC_organoid_source_data_and_code_v6.zip
```

## Find an input, result or figure

| Archive | Contents |
| --- | --- |
| `Oslo_STRATEGIC_primary.zip` | Frozen v6 inputs and outputs for the primary comparison, including Oslo expression and DSS, STRATEGIC expression and GR-AUC, coded donor linkage, weights, gene list and primary analysis scripts. The three-drug matrix and contrast estimates underlie Figure 2. |
| `Additional_file_2_Mannheim.zip` | Gene-wise expression midranks, donor mapping, two single-agent response extracts, predictions, bootstrap intervals, code for Figure 3, and source-reconstruction scripts. The 150-gene and 149-gene checks are both included. |
| `Additional_file_3_Paired_models.zip` | Five external series, with five 5-FU comparisons and one exploratory SN-38 comparison. Table S1 reports paired estimates and intervals. `paired_metrics.csv` lists finite bootstrap counts (`matched_finite`, `other_finite`, `delta_finite`) and links to outcome sources. The archive also contains donor scores, response ranks, score kernels and scripts. |
| `Additional_file_5_Lapatinib_analysis.zip` | Test-donor omissions, single-drug comparators, training-donor refits and scripts for supplementary Figure S2, Figure S3 and Tables S2–S5. The `manuscript_figures` directory supplies the current Figure 1 and graphical abstract scripts. |

The numbered ZIP names identify the analysis modules and are retained so that the original commands continue to work. The journal supplements are the human-readable documents. Each ZIP contains SHA-256 checksums. Figure 3 in this manuscript shows the Mannheim results. Figure 3 in the historical v6 record shows the earlier Oslo HER2 analysis, now a supplementary figure. Figure instructions and optional plotting dependencies are listed in the sensitivity archive's README. The complete v6 input may be used wherever a plotting or sensitivity script accepts the compact primary ZIP.

The public Mannheim replay uses donor midranks calculated separately for each gene, retaining ties. The raw probe intensities and normalized expression R object remain at their original sources. For the five additional series the public donor table uses within-series, within-drug outcome midranks. These transformations preserve all rank-based comparisons. The original model, transformation and paired bootstrap definitions are given in each module. Cohort-specific assay scales and the sign conventions applied to them are documented in the manuscript and input metadata.

## Citation

For reproducing this study, cite Yu Y, Liu F, Hu Y and Zhang H, *Drug-matched versus other-drug training for RNA-based ranking of colorectal cancer organoid sensitivity: a paired cross-centre study*, v9, Zenodo, together with the relevant source studies. [Zenodo v9 DOI 10.5281/zenodo.25091422](https://doi.org/10.5281/zenodo.25091422) · [Citation metadata](CITATION.cff)

The version-independent DOI resolves to the latest published release in this series. [All versions DOI 10.5281/zenodo.24710217](https://doi.org/10.5281/zenodo.24710217)
