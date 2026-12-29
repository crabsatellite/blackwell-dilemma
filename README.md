> **Archived:** Preserved as the public archive of the pre-registered prediction experiment and earlier Lean 4 (`v4.30.0-rc2`) proofs. The current paper edition's `v4.34.1` Lean 4 formalization lives at https://github.com/CrabResearch/blackwell-dilemma-lean4.

# When More Payoff Information Hurts

[Objective Alignment under Endogenous Feasibility](https://doi.org/10.5281/zenodo.19251486) studies what a more accurate report does for a manager and a planner whose objectives can differ.

## Binary experiment

In the lean4 directory with elan installed, run

    lake exe cache get
    lake env lean ReportComparison.lean

[ReportComparison.lean](lean4/ReportComparison.lean) covers the four entries of the paper appendix. Within namespace ReportComparison, forward_flip constructs the forward error probability, reverse_ceiling bounds reverse agreement, strict_report_comparison combines them and reversal compares the two terminal rewards. The conditional laws and payoff expressions are the inputs. The decision tree, posterior argument, convexity test and unique optimum for noisy scores are explained in the paper.

## Forecasts and replication

The two measures have different predictions.

* [March 26 text](https://github.com/crabsatellite/blackwell-dilemma/blob/ddcf413279a89/prediction.md). With the tracker baseline and separately reconstructed commit windows, PydanticAI beats LangChain on the composite. LangChain places second on May 21. That is partial falsification under the text's own top-three criterion. The June 19 extension places it third.
* [March 27 attachment](https://zenodo.org/records/19251487). The three fork-ratio predictions all hold. A [snapshot](https://github.com/crabsatellite/blackwell-dilemma/commit/c8df5e177c710) with a post-baseline count predates creation of the archive record that day. The rules were documented before the May endpoint. The available timestamps leave open who had viewed intermediate observations. The statement about absence of prior observations in the historical results note goes beyond these records.

All three fork conditions concern one shared ranking. Under uniform rank permutations 999,841 of 3,628,800 orders meet all three. Absolute fork gains give a positive correlation with starting stars. The software observations do not identify how information affects welfare.

Extract DecisionEvidence.zip from the paper archive and run "python scorecards.py" with Python 3.10 or later. To reproduce from this tree, put [the script](verification/scorecards.py), [the snapshot series](data/snapshots.json) and [the window counts](verification/live_prediction_verification_2026-05-21.json) in the same working directory. Compare the output with [the report](verification/scorecards-report.json), including the input hashes. Calculation is offline and uses the archived input counts.

The earlier numbered declaration maps and verification scripts belong to the [August companion](https://github.com/crabsatellite/blackwell-dilemma/tree/85e9e61a3df56f41bd00e64abe8883e4d2f86ca1). They are preserved for reference. Follow the named appendix declarations for the present paper.

MIT license for code. Original records and their history remain available.
