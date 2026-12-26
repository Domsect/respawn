# Incident status drill

Use a pretend clock and a local scratchpad. **Send nothing.** Imagine that
report downloads fail during a rebuild. Advance through the cues below,
drafting one update every 15 minutes, even when nothing changes.

| Minute | Simulated cue | Example draft |
| --- | --- | --- |
| 0 | Downloads fail. | Reports are unavailable. We're checking storage. Next update at T+15. |
| 15 | No new evidence. | Downloads still fail. Storage checks continue; the cause is unknown. Next update at T+30. |
| 30 | A sample download succeeds. | One report downloaded successfully. We're checking other reports. Next update at T+45. |
| 45 | All sample checks pass. | Downloads are working again across the sample set. Drill closed. |

Record each draft's minute. Repeat without the T+15 draft: the T+30
draft doesn't erase the missed slot. A pass means no missing slots.

Run `python3 -m doctest examples/incident-status.md` from the repo root
to check both logs offline. Substitute your own minutes to score a run.

```pycon
>>> def missed(minutes):
...     return sorted(set(range(0, 46, 15)) - set(minutes))
>>> missed([0, 15, 30, 45])
[]
>>> missed([0, 30, 45])
[15]

```
