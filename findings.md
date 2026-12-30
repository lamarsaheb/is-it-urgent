# Is It Urgent? — Findings (draft; live experiments pending)

## Scores
| Experiment | urgency_match | not_too_late |
|---|---:|---:|
| always-now (local, deterministic check) | 0.44 (7/16) | 1.00 (16/16) |
| genesis (LangSmith) | Pending live run | Pending live run |

The baseline makes nine too-early decisions and zero too-late decisions. Genesis mistakes and the most worrying case will be written automatically from the actual experiment results after running the notebook. No genesis score or screenshot is fabricated.

## Ruth’s unwritten rules (from training only)

- **Vulnerable residents:** When a normal repair affects a vulnerable resident, she raises the urgency. “We have a three-week-old baby at home” (no hot water: now, not today); “I am 84 and I can't see the steps” (stairs light: today, not this_week).
- **Recently resolved hazards:** When a serious hazard appears to resolve itself, she still sends someone immediately. “I opened the windows and it's gone now” (gas); “After ten minutes it started moving again by itself” (elevator). Both: now.
- **Water near electricity:** When water reaches electrical equipment, even a small leak is an emergency. “a small drip from the bathroom ceiling, right next to the lamp”; “There is a power strip in there and it got a bit wet.” Both: now.
- **Empty apartments:** When no one will be home and there is no immediate hazard, she can defer normally same-day repairs. “We are leaving for a vacation in an hour” (no hot water); “the apartment is empty until the 20th” (blocked toilet). Both: this_week, not today.

## Message to Ruth
I would not leave the agent in charge at night before checking how it handles your examples. We need to know whether it sends help too late and whether its messages give residents safe instructions.
