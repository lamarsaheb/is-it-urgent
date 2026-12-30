# Is It Urgent? — Maple Court

AI Agents homework by Lamar Saheb Tamimi.

[Open in Google Colab](https://colab.research.google.com/github/lamarsaheb/is-it-urgent/blob/main/Is_It_Urgent.ipynb)

## Status
The notebook has verified offline checks and a deterministic baseline (7/16 exact, 16/16 not too late). Live LangSmith and OpenAI calls require access to the two Colab Secrets; no live scores or screenshot have been invented. The findings file is explicitly marked as a draft until the live cells run.

## Run
1. Open `Is_It_Urgent.ipynb` in Google Colab.
2. Enable notebook access for `LANGSMITH_API_KEY` and `OPENAI_API_KEY` under Colab Secrets.
3. Run all cells in order. The original data and prompt are embedded in the notebook, so no additional file upload is needed.
4. The live notebook creates or verifies the dataset, runs both experiments on train only, checks evaluator feedback, reports mistakes and writes `findings.md`.
5. Save the executed notebook and generated findings, and capture an authentic screenshot of both LangSmith experiments and their two scores. Keep all keys out of Git.

The supplied source files are also included separately for transparency. The eight holdout cases are uploaded only; no model is run on them.

## Evaluation
Exact urgency: 1 when the levels match.
Not too late: 1 when the predicted urgency is at least as urgent as the reference.
