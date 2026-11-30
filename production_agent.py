"""
Production Order Planning
A prototype combining delay-risk prediction with rule-based scheduling. All training and production data are fictional.
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple

import pandas as pd
from sklearn.tree import DecisionTreeClassifier


@dataclass
class Order:
    order_id: str
    processing_time: int
    due_time: int
    priority: int
    machine_type: str


@dataclass
class Machine:
    machine_id: str
    machine_type: str
    available_at: int = 0


def make_training_data() -> Tuple[pd.DataFrame, pd.Series]:
    """Create illustrative training examples using a made-up labelling rule."""
    rows = []
    labels = []

    for processing_time in range(1, 11):
        for due_in in range(1, 13):
            for priority in range(1, 4):
                
                risk_label = int(
                    processing_time > due_in
                    or (processing_time >= due_in - 1 and priority == 1)
                )
                rows.append({
                    "processing_time": processing_time,
                    "due_in": due_in,
                    "priority": priority,
                })
                labels.append(risk_label)

    return pd.DataFrame(rows), pd.Series(labels, name="delay_risk")


def train_delay_model() -> DecisionTreeClassifier:
    """Train a small decision tree on the synthetic examples."""
    features, labels = make_training_data()
    model = DecisionTreeClassifier(max_depth=3, random_state=42)
    model.fit(features, labels)
    return model


def predict_delay_risk(
    model: DecisionTreeClassifier, order: Order, start_time: int
) -> float:
    """Return the model's estimated probability of the late class (class 1)."""
    due_in = max(order.due_time - start_time, 0)
    sample = pd.DataFrame([{
        "processing_time": order.processing_time,
        "due_in": due_in,
        "priority": order.priority,
    }])
    class_one_index = list(model.classes_).index(1)
    return float(model.predict_proba(sample)[0][class_one_index])


class ProductionAgent:
    """Greedy agent that ranks feasible order-machine pairs."""

    def __init__(self, model: DecisionTreeClassifier) -> None:
        self.model = model

    def choose_action(
        self, orders: List[Order], machines: List[Machine]
    ) -> Tuple[Order, Machine, int, float]:
        candidates = []

        for order in orders:
            for machine in machines:
                if machine.machine_type != order.machine_type:
                    continue

                start_time = machine.available_at
                risk = predict_delay_risk(self.model, order, start_time)

                
                score = (
                    2.0 * order.priority
                    + 5.0 * risk
                    - 0.15 * start_time
                )
                candidates.append((score, order, machine, start_time, risk))

        if not candidates:
            raise RuntimeError("No feasible order-machine assignment found.")

        # Highest score wins
        score, order, machine, start_time, risk = max(
            candidates,
            key=lambda item: (
                item[0],
                -item[3],
                item[1].order_id,
                item[2].machine_id,
            ),
        )
        return order, machine, start_time, risk


def create_example_orders() -> List[Order]:
    return [
        Order("O-101", 4, 7, 3, "cutting"),
        Order("O-102", 3, 5, 2, "assembly"),
        Order("O-103", 6, 12, 1, "cutting"),
        Order("O-104", 2, 4, 3, "assembly"),
        Order("O-105", 5, 10, 2, "cutting"),
        Order("O-106", 3, 9, 1, "assembly"),
    ]


def create_machines() -> List[Machine]:
    return [
        Machine("C-1", "cutting"),
        Machine("C-2", "cutting"),
        Machine("A-1", "assembly"),
    ]


def build_schedule(
    orders: List[Order],
    machines: List[Machine],
    agent: ProductionAgent,
) -> List[Dict[str, object]]:
    remaining = orders.copy()
    schedule = []

    while remaining:
        order, machine, start_time, risk = agent.choose_action(
            remaining, machines
        )
        finish_time = start_time + order.processing_time
        tardiness = max(0, finish_time - order.due_time)

        schedule.append({
            "order": order.order_id,
            "machine": machine.machine_id,
            "start": start_time,
            "finish": finish_time,
            "due": order.due_time,
            "priority": order.priority,
            "predicted_delay_risk": risk,
            "late_by": tardiness,
        })

        machine.available_at = finish_time
        remaining.remove(order)

    return schedule


def print_results(schedule: List[Dict[str, object]]) -> None:
    print("\nProduction order plan")
    print("=====================")
    columns = [
        ("order", 8), ("machine", 8), ("start", 7), ("finish", 8),
        ("due", 5), ("priority", 9), ("predicted_delay_risk", 23),
        ("late_by", 8),
    ]
    header = "".join(f"{name:<{width}}" for name, width in columns)
    print(header)

    for row in schedule:
        print(
            f"{row['order']:<8}{row['machine']:<8}"
            f"{row['start']:<7}{row['finish']:<8}{row['due']:<5}"
            f"{row['priority']:<9}{row['predicted_delay_risk']:<23.2f}"
            f"{row['late_by']:<8}"
        )

    late_orders = sum(int(row["late_by"]) > 0 for row in schedule)
    total_tardiness = sum(int(row["late_by"]) for row in schedule)

    print(f"\nOrders planned: {len(schedule)}")
    print(f"Late orders: {late_orders}")
    print(f"Total time after due dates: {total_tardiness}")


def main() -> None:
    model = train_delay_model()
    agent = ProductionAgent(model)
    orders = create_example_orders()
    machines = create_machines()

    schedule = build_schedule(orders, machines, agent)
    print_results(schedule)


if __name__ == "__main__":
    main()
