# CMMLU for Inspect

Replication of [CMMLU](https://arxiv.org/abs/2306.09212) — *Measuring a Massive Chinese Language Understanding and Reasoning Benchmark* (Li et al., arXiv:2306.09212) — as an [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) evaluation task.

## What it measures

11,914 multiple-choice questions across 67 Chinese subjects (engineering, natural science, humanities, social science), testing knowledge and reasoning in Chinese.

## Data provenance

Questions vendored from the official benchmark repository [haonan-li/CMMLU](https://github.com/haonan-li/CMMLU) at pinned commit `d6e7b716d8ac694f38969a6c0407437d1fded799` (branch `master`). Original data license: **CC BY-NC-SA 4.0** (non-commercial research use).

## Usage

```bash
uv sync
uv run inspect eval cmmlu_inspect/cmmlu.py@cmmlu --model <model>
# single subject:
uv run inspect eval cmmlu_inspect/cmmlu.py@cmmlu --model <model> --task-args '{"subjects": "agronomy", "max_samples": 50}'
```

## Implementation notes

- Standard 4-option (A/B/C/D) multiple-choice harness using Inspect's `multiple_choice()` solver and `choice()` scorer.
- `subjects="all"` runs all 67 subjects; `subset` selects `test` (default) or `dev`.
- Scoring is exact letter match against the gold `Answer` column.

## License

Data: CC BY-NC-SA 4.0 (upstream). Code in this repository: MIT.
