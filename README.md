# AI Evaluation Pipeline

## Project Overview

An independent practical AI evaluation project exploring automated benchmark testing, factual accuracy, response grading, investigative research and model failure analysis.

## Skills Demonstrated

- AI benchmark evaluation
- Benchmark question authoring
- Factual verification and research
- Search trajectory analysis
- AI red-teaming
- Failure classification
- Automated exact-match grading
- Python and pandas
- API integration
- Token usage and cost estimation

## Evaluation Methodology

The Python pipeline reads questions and reference answers from a CSV dataset, sends questions independently to an AI model, captures responses, performs normalized exact-match grading and exports evaluation results.

Reference answers are withheld from the model during testing.

## Experimental Results

| Metric | Result |
|---|---|
| Model | gpt-6-luna |
| Questions evaluated | 10 |
| Exact-match correct answers | 9 |
| Exact-match incorrect answers | 1 |
| Automated accuracy | 90% |
| Human-reviewed factual accuracy | 100% |
| Estimated API cost | $0.000144 |

## Failure Analysis

The model correctly identified the SI unit of force as "newton (N)". However, the automated evaluator assigned a score of zero because the reference answer was "Newton".

This demonstrates a false negative caused by the limitations of exact-match grading rather than a factual knowledge failure.

Potential improvements include accepted-answer aliases, semantic grading and human review of ambiguous responses.

## Benchmark Familiarity

Additional independent practice covered:

- SimpleQA
- BrowseComp
- GAIA
- Humanity's Last Exam
- Original investigative benchmark authoring
- Search trajectory analysis
- Factual and reasoning red-teaming

These exercises were introductory practice evaluations rather than official benchmark submissions.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a local `.env` file containing your own API key.

Run the evaluation:

```bash
python evaluate.py
```

## Limitations

- Small evaluation dataset.
- Closed-book evaluation without web search.
- Limited API error handling.
- Exact-match grading may reject semantically correct answers.
- Results are not representative of overall model capabilities.

## Author

Akinyemi Morenikeji Stella

B.Sc. Zoology, First Class Honours — University of Ibadan.

Independent project exploring AI evaluation, scientific research and data analysis.