"""Local integration checks; no network or real model invocations."""
from types import SimpleNamespace
from unittest.mock import Mock
import ast
import nbformat
from pathlib import Path
from tempfile import TemporaryDirectory
import os

nb = nbformat.read("Is_It_Urgent.ipynb", as_version=4)
ns = {}
for c in nb.cells:
    if "offline" in c.metadata.get("tags", []):
        exec(c.source, ns)

# Test actual notebook functions with a fake LangSmith API; no credentials.
def load_defs(i):
    parsed = ast.parse(nb.cells[i].source)
    selected = [n for n in parsed.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))]
    exec(compile(ast.Module(body=selected, type_ignores=[]), "<test>", "exec"), ns)

load_defs(9)
load_defs(11)
ns["DATASET_NAME"] = "maple-court-messages"
class FakeClient:
    def __init__(self):
        self.dataset = None
        self.examples = []
        self.created = 0
    def has_dataset(self, **kwargs): return self.dataset is not None
    def create_dataset(self, **kwargs):
        self.dataset = SimpleNamespace(id="dataset")
        return self.dataset
    def read_dataset(self, **kwargs): return self.dataset
    def create_examples(self, dataset_id, examples):
        for x in examples:
            self.examples.append(SimpleNamespace(id=len(self.examples)+1,
                inputs=x["inputs"], outputs=x["reference_outputs"], split=x["split"]))
        self.created += len(examples)
    def list_examples(self, dataset_id, splits=None):
        return iter(e for e in self.examples if splits is None or e.split in splits)

client = FakeClient()
dataset, train = ns["upload_and_verify_dataset"](client, ns["rows"])
assert client.created == 24 and len(train) == 16
dataset, train = ns["upload_and_verify_dataset"](client, ns["rows"])
assert client.created == 24
ns.update(client=client, train_examples=train)
received = []
def fake_evaluate(target, **kwargs):
    received.extend(kwargs["data"])
    assert len(kwargs["evaluators"]) == 2
    assert kwargs["num_repetitions"] == 1
    result = []
    for e in kwargs["data"]:
        outputs = target(e.inputs)
        evals = [SimpleNamespace(**func(outputs, e.outputs)) for func in kwargs["evaluators"]]
        result.append({"run": SimpleNamespace(error=None, outputs=outputs), "example":e,
                       "evaluation_results": {"results":evals}})
    return result
ns["evaluate"] = fake_evaluate
result = ns["run_train_experiment"](ns["always_now"], "always-now")
records = ns["experiment_records"](result)
assert ns["summarize_records"](records) == ns["baseline_offline"]
assert len(received) == 16 and all(e.split == "train" for e in received)

# Verify the model target passes only the unchanged system prompt and message.
from typing import Literal
from pydantic import BaseModel
ns.update(Literal=Literal, BaseModel=BaseModel)
load_defs(13)
fake = Mock()
fake.invoke.return_value = ns["Decision"](urgency="today", reply="Test only")
ns["structured_model"] = fake
assert ns["genesis"]({"message": "test message"}) == {"urgency":"today","reply":"Test only"}
fake.invoke.assert_called_once_with([("system", ns["GENESIS_PROMPT"]), ("human","test message")])

# Check findings generation using a synthetic prediction fixture, never a real model score.
cell = ast.parse(nb.cells[16].source)
selected = [n for n in cell.body if isinstance(n, (ast.FunctionDef, ast.Assign)) and (
    isinstance(n, ast.FunctionDef) or (isinstance(n.targets[0], ast.Name) and n.targets[0].id=="RULES"))]
exec(compile(ast.Module(body=selected, type_ignores=[]), "<findings_test>", "exec"), ns)
fixture = [{"message": r["message"],"actual": r["urgency"], "expected":r["urgency"]} for r in ns["train_rows"]]
fixture[0]["actual"]="today"
fixture[1]["actual"]="now"
summary = ns["summarize_records"](fixture)
mistakes = [r for r in fixture if r["actual"] != r["expected"]]
report = ns["findings_text"](ns["baseline_offline"], summary, mistakes)
assert "1 too early and 1 too late" in report and "14/16" in report
assert "three-week-old baby" in report
assert "## Message to Ruth" in report
assert ns["GENESIS_PROMPT"].encode() == Path("genesis_prompt.txt").read_bytes()
assert ns["csv_bytes"] == Path("messages.csv").read_bytes()
print("Local mocked integration tests PASSED: dataset upload/reuse, train isolation, evaluation feedback, structured output, report generation, exact input bytes.")
