# Work Sample: Rule-Based AI Agent for Production Scheduling

**Purpose:** A small, self-contained demonstration of agent-based decision-making in a simplified production environment.

This project is an illustrative independent work sample prepared to demonstrate programming, algorithmic thinking, and interest in AI agents for production systems. It is not presented as prior industrial or professional experience.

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

The job with the highest score is selected. This is a simple heuristic policy, not a trained reinforcement-learning model. The weights can be changed in `Agent.__init__`.

## What this demonstrates
- Python programming and modular code structure
- State representation for a simplified production system
- An agent that observes the current state and selects actions
- Rule-based planning and scheduling
- Evaluation using completion time and tardiness metrics

## Possible extensions
- Compare the heuristic with FIFO, shortest-processing-time, or earliest-due-date baselines
- Add machine failures and rescheduling
- Learn the policy from simulated data or use reinforcement learning
- Connect the agent to an LLM-based planning interface

## Files
- `production_agent.py` — runnable simulation and agent
- `README.md` — project description and instructions
