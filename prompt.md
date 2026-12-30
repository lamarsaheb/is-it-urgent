# Prompt supplied to Codex

User instruction: **do it alone**.

Attached assignment: *AI_Agents_Homework_Is_It_Urgent.pdf*, with `messages.csv` and `genesis_prompt.txt`.

Implementation brief derived from the supplied assignment: read only the 16 training examples and compare them with the handbook. Create a self-contained Colab notebook using the original prompt unchanged and structured output from one inexpensive model call. Upload 24 examples to LangSmith as maple-court-messages with train/holdout splits; run always-now before genesis on the 16 training examples only. Implement and test urgency_match and not_too_late in pure Python. Print every genesis mismatch and its direction, then generate a one-page findings.md with actual scores, mistakes, at least three unwritten rules quoted from the training examples, and a short message to Ruth. Load credentials only from Colab Secrets. Do not invent model responses, scores or screenshots. Prepare the required public repository contents for submission.
