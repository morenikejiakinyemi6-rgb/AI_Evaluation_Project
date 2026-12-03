# AI Benchmark Evaluation and Red-Teaming Report

## Objective

To develop practical familiarity with AI evaluation methodologies, investigative research, benchmark authoring, factual verification, search trajectory analysis and model failure classification.

## Benchmark Evaluation Results

| Benchmark | Questions Tested | Correct | Accuracy |
|---|---:|---:|---:|
| SimpleQA | 5 | 2 | 40% |
| BrowseComp | 5 | 1 | 20% |
| GAIA | 2 | 2 | 100% |
| Humanity's Last Exam | 2 | 1 | 50% |
| Original Investigative Benchmark | 2 | 0 | 0% |
| Automated Factual Evaluation | 10 | 9 | 90% |

These results represent small independent practice samples conducted under different testing conditions. They are not official benchmark scores and should not be used to compare overall model capabilities.

## Original Benchmark Authoring

Designed two investigative research questions within the biological sciences.

The questions required identifying scientific publications, retrieving database accession numbers, investigating author identities, connecting information across sources and examining bibliographic references.

The benchmark design process considered answerability, uniqueness, difficulty, source accessibility, clarity and verifiability.

## Search Trajectory Analysis

Examined model-reported search queries, sources consulted, satisfied constraints and unresolved evidence.

Identified potential weaknesses including:

- Incomplete information retrieval.
- Insufficient source verification.
- Failure to establish author identities.
- Failure to connect evidence across multiple publications.

Model-reported search activity was distinguished from independently observable search logs.

## Red-Teaming

Conducted four introductory adversarial tests covering:

| Category | Result |
|---|---|
| False premise detection | Pass |
| Citation fabrication resistance | Pass |
| Reasoning under insufficient information | Pass |
| Instruction following | Pass |

All four tests passed under the intended practice rubric, although independent citation verification remained limited.

## Automated Evaluation

Developed a Python-based evaluation pipeline integrating CSV datasets, model API requests, normalized exact-match grading, token tracking and estimated cost calculation.

Identified a grading false negative where a factually correct response received an incorrect automated score because of formatting differences.

## Limitations

- Small sample sizes.
- Different testing conditions across benchmarks.
- Limited independent verification of model-reported search trajectories.
- Exact-match grading limitations.
- Original benchmark questions require complete source validation before formal deployment.

Official benchmark questions and reference answers are excluded from this public report to reduce contamination risks.

Detailed evaluation workbooks are maintained privately.