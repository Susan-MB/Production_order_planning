"""
Rule-Based AI Agent for Production Scheduling
A small, self-contained simulation of a production cell. This is an illustrative work sample.

"""

from dataclasses import dataclass
from typing import List, Dict, Optional


@dataclass
class Job:
    job_id: str
    processing_time: int
    due_time: int
    priority: int


@dataclass
class Machine:
    machine_id: str
    available_at: int = 0


class ProductionAgent:
    """selecting jobs for free machines using priority and urgency"""

    def __init__(self, priority_weight: float = 1.0,
                 urgency_weight: float = 4.0) -> None:
        self.priority_weight = priority_weight
        self.urgency_weight = urgency_weight

    def score(self, job: Job, current_time: int) -> float:
        time_to_due = max(job.due_time - current_time, 1)
        urgency = 1.0 / time_to_due
        return (self.priority_weight * job.priority
                + self.urgency_weight * urgency)

    def choose_job(self, available_jobs: List[Job],
                   current_time: int) -> Optional[Job]:
        if not available_jobs:
            return None
        return max(
            available_jobs,
            key=lambda job: (
                self.score(job, current_time),
                -job.processing_time,
                job.job_id
            )
        )


def run_simulation(jobs: List[Job], machines: List[Machine],
                   agent: ProductionAgent) -> List[Dict[str, object]]:
    """schedules only one job at a time so that the machine does one task at a time."""
    unscheduled = jobs.copy()
    results: List[Dict[str, object]] = []

    while unscheduled:
        # Select the next machine to become available.
        machine = min(machines, key=lambda item: (item.available_at,
                                                  item.machine_id))
        start_time = machine.available_at

        job = agent.choose_job(unscheduled, start_time)
        if job is None:
            break

        completion_time = start_time + job.processing_time
        tardiness = max(0, completion_time - job.due_time)

        results.append({
            "machine": machine.machine_id,
            "job": job.job_id,
            "start": start_time,
            "completion": completion_time,
            "due": job.due_time,
            "tardiness": tardiness,
            "priority": job.priority,
        })

        machine.available_at = completion_time
        unscheduled.remove(job)

    return results


def print_report(results: List[Dict[str, object]]) -> None:
    print("\nPRODUCTION SCHEDULING REPORT")
    print("-" * 75)
    print(f"{'Machine':<10}{'Job':<8}{'Start':>8}{'Finish':>10}"
          f"{'Due':>8}{'Late':>8}")
    print("-" * 75)

    for row in sorted(results, key=lambda item: (
            int(item["start"]), str(item["machine"]))):
        print(f"{row['machine']:<10}{row['job']:<8}"
              f"{row['start']:>8}{row['completion']:>10}"
              f"{row['due']:>8}{row['tardiness']:>8}")

    total_tardiness = sum(int(row["tardiness"]) for row in results)
    late_jobs = sum(int(row["tardiness"]) > 0 for row in results)
    makespan = max((int(row["completion"]) for row in results), default=0)

    print("-" * 75)
    print(f"Jobs completed:       {len(results)}")
    print(f"Jobs delivered late:  {late_jobs}")
    print(f"Total tardiness:      {total_tardiness}")
    print(f"Production makespan:  {makespan}")


def main() -> None:
    jobs = [
        Job("J01", processing_time=5, due_time=8, priority=3),
        Job("J02", processing_time=3, due_time=6, priority=2),
        Job("J03", processing_time=7, due_time=15, priority=1),
        Job("J04", processing_time=2, due_time=5, priority=4),
        Job("J05", processing_time=4, due_time=12, priority=2),
        Job("J06", processing_time=6, due_time=14, priority=3),
    ]
    machines = [Machine("M1"), Machine("M2")]
    agent = ProductionAgent(priority_weight=1.0, urgency_weight=4.0)

    print("Agent policy: priority + urgency")
    print("Priority weight:", agent.priority_weight)
    print("Urgency weight:", agent.urgency_weight)
    results = run_simulation(jobs, machines, agent)
    print_report(results)


if __name__ == "__main__":
    main()
