# Work Sample: Rule-Based AI Agent for Production Scheduling

**Purpose:** A small, illustrative self-contained demonstration of agent-based decision-making in a simplified production environment.

## Scenario
A production cell has two machines and several jobs. Each job has:
- a processing time,
- a due time,
- a priority score.

At each decision step, a scheduling agent selects the next available job for each free machine. It uses a transparent scoring rule that combines job priority and urgency (how close the due time is). The simulation then reports completion times and lateness.

## Run
Requires Python 3.9+ and no external packages.

```bash
python production_agent.py
```

## Agent decision rule
For each free machine, the agent considers jobs that have not yet been scheduled and scores them using:

`score = priority_weight * priority + urgency_weight / max(time_to_due, 1)`

The job with the highest score is selected. This is just a simple heuristic policy. The weights can be changed in `Agent.__init__`.

## Possible extensions
- Compare the heuristic with FIFO, shortest-processing-time, or earliest-due-date baselines
- Add machine failures and rescheduling
- Learn the policy from simulated data or use reinforcement learning
- Connect the agent to an LLM-based planning interface

## Files
- `production_agent.py` — runnable simulation and agent
- `README.md` — project description and instructions
