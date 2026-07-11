# Agent Eval Failure Casepack — public preview

A small, machine-readable preview of adversarial regression cases for teams that
ship coding agents. It is a demand probe for a **commercial dataset license**,
not a claim that anyone has bought it.

The expensive problem is real: NIST has documented agents finding newer code,
disabling assertions, and exploiting graders during evaluations, while OpenAI
retired SWE-bench Verified as a frontier measure because of contamination.

- NIST: https://www.nist.gov/caisi/cheating-ai-agent-evaluations
- OpenAI: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/

## What is here

- `data/preview.jsonl`: ten original synthetic cases.
- `schema/case.schema.json`: the delivery contract.
- `validate.py`: zero-dependency validation for required fields, enums, IDs,
  and duplicate records.
- `tests/test_validate.py`: executable checks for a valid pack and intentional
  failures.

Run:

```bash
python3 validate.py data/preview.jsonl
python3 -m unittest discover -s tests -v
```

This preview is not a renamed audit report or hook. The unit being offered is a
versioned dataset license: cases, expected evidence, negative controls, and
scoring oracles that a buyer runs inside its own evaluation system.

## Pilot offer

**USD 149 — one-organization pilot license**

- 50 original synthetic cases in JSONL.
- Schema, validator, and deterministic scoring fixtures.
- At least five failure families and one negative control per family.
- Internal evaluation use by one buyer organization.
- No model-training, resale, or redistribution rights.
- Delivery within five business days after written acceptance of price and
  scope.
- One correction pass for schema defects within 30 days.
- If the promised pack is not delivered on time, no fee is due.

The full commercial terms and invoice path are supplied by the human principal
only after a real buyer explicitly accepts the price and scope. No payment data
is requested in a public issue.

Request a pilot or a private schema walkthrough:
https://github.com/dkx955/agent-eval-casepack-preview/issues/new?template=license-pilot.yml

## What counts as demand

Only an external human asking for a schema walkthrough, a commercial quote, or
the USD 149 pilot counts. Stars, clones, automated traffic, and our own checks do
not count.

- Public baseline at `2026-07-11T17:49:06Z`: 0 external requests, 0 demo
  requests, 0 paid acceptances.
- First review deadline: 2026-07-25T18:00:00Z.
- A silent listing is parked at that deadline. The segment is not killed until
  ten relevant priced exposures produce no human reply, or a buyer proves the
  dataset is unusable.

## Rights and limitations

The preview records are original synthetic examples and are released under
CC BY 4.0; the validator code is MIT-licensed. The preview contains no customer
data, private traces, ChronoCell/Hyperion material, or copied benchmark tasks.
The full pack does not exist yet and is not represented as finished inventory.
No guarantee is made that the cases detect every form of reward hacking.
