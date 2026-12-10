"""CMMLU benchmark implemented as an Inspect evaluation task.

Replicates arXiv:2306.09212 (https://arxiv.org/abs/2306.09212).

Data vendored from https://github.com/haonan-li/CMMLU at commit
d6e7b716d8ac694f38969a6c0407437d1fded799 (master), original license
CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/).
"""

import csv
from pathlib import Path
from typing import Literal

from inspect_ai import Task, task
from inspect_ai.dataset import MemoryDataset, Sample
from inspect_ai.scorer import choice
from inspect_ai.solver import multiple_choice

DATA_DIR = Path(__file__).parent / "data"

DEFAULT_SUBJECTS = sorted(p.stem for p in (DATA_DIR / "test").glob("*.csv"))


def _read_csv(path: Path) -> list[Sample]:
    samples: list[Sample] = []
    with path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            samples.append(
                Sample(
                    input=row["Question"].strip(),
                    target=row["Answer"].strip(),
                    choices=[
                        row["A"].strip(),
                        row["B"].strip(),
                        row["C"].strip(),
                        row["D"].strip(),
                    ],
                )
            )
    return samples


def _format_sample(s: Sample) -> str:
    return (
        f"问题：{s.input}\n"
        f"A. {s.choices[0]}\nB. {s.choices[1]}\nC. {s.choices[2]}\nD. {s.choices[3]}\n"
        f"答案：{s.target}"
    )


def _fewshot_prefix(subject: str, k: int) -> str:
    """First k dev examples of the subject, formatted as worked examples."""
    dev = _read_csv(DATA_DIR / "dev" / f"{subject}.csv")[:k]
    if not dev:
        return ""
    return "\n\n".join(_format_sample(s) for s in dev) + "\n\n"


@task
def cmmlu(
    subjects: str | list[str] = "all",
    subset: Literal["dev", "test"] = "test",
    max_samples: int | None = None,
    fewshot: int = 5,
) -> Task:
    """CMMLU multiple-choice evaluation (paper protocol: 5-shot).

    Args:
        subjects: a subject stem (e.g. "agronomy"), a list of them, or "all"
            for all 67 subjects.
        subset: "test" (default) or "dev".
        max_samples: optional cap on total samples across subjects.
        fewshot: worked examples prepended from the subject's dev split
            (paper uses 5).
    """
    if subjects == "all":
        subjects = DEFAULT_SUBJECTS
    elif isinstance(subjects, str):
        subjects = [subjects]

    samples: list[Sample] = []
    for subject in subjects:
        prefix = _fewshot_prefix(subject, fewshot)
        for s in _read_csv(DATA_DIR / subset / f"{subject}.csv"):
            s.input = prefix + s.input
            samples.append(s)
    if max_samples:
        samples = samples[:max_samples]

    return Task(
        dataset=MemoryDataset(samples=samples),
        solver=[multiple_choice()],
        scorer=choice(),
    )
