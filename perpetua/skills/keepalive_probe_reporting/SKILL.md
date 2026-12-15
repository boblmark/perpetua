# Keepalive Probe Reporting

## Define finished for a probe

- Treat a keepalive, refresh, or watchdog run as finished when it probed the target and recorded the true state with the probe used, the result, and the time, even when that state is down.

- Reserve an unfinished or failed ending for a run that could not probe at all, such as a tool error before any reading was taken.

- State the one action that would change the state and who owns it, such as a manual start, a reconnect, or a repair, so the next run does not rediscover it.

## Classify the failure before acting

- Read the exact failure text first and sort it into dependency down, account not connected, user action required, worker startup timeout, or shared infrastructure error such as a database pool timeout.

- Probe the target, then compare the result with memory and the last run result, and treat an unchanged known down state as confirmation rather than a new incident.

- Stop retrying inside the run when the state needs a user action, such as reconnecting an account or starting a stopped host, because no retry in the same run can clear it.

- Treat simultaneous failures across unrelated jobs as shared infrastructure trouble, wait for the next scheduled run, and do not restart individual services on that evidence alone.

## Set cadence and backoff

- Set the run interval longer than the worker startup timeout plus the probe time, so a new run never starts while the previous worker is still starting.

- Add backoff after repeated identical failures by lengthening the interval, and restore the normal interval only after a verified success. Keep a slower probe running while backed off, because a fully paused job can never observe the recovery that would restore it.

- Write the job so one run per target is in flight at a time, and a run that finds the previous run still going records that and ends instead of probing in parallel.

- Prefer a cheap direct probe over starting a full worker when the question is only whether the target answers.

- Change cadence only within the scope the user approved for that job, and record the change and its reason where the next session will see it. Pause a job outright only when a user action must clear the state first and a named trigger will resume it.

## Report state changes, not repetitions

- Record every run result in the job record, but notify the user only on the first transition into a down state, a change in the failure mode, and the verified recovery.

- Include the count and span of repeated identical failures when you do report, so the user sees a pattern instead of separate alarms.

- Batch user action items from several blocked jobs into one list with the exact step for each, instead of repeating one item per failed run.

- Verify a claimed recovery with one direct probe of the target itself, such as its health endpoint or a real request, rather than a process listing or a relayed status, and name that probe result in the recovery report.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Move a pure probe into a lightweight script or hook that wakes an agent only on a state change, when the check needs no judgment.

- Use a single fleet recovery pass after a machine swap instead of many independent keepalives racing to restart the same services.

