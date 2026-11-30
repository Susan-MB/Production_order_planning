# Production Order Planning

A small Python prototype combining delay-risk prediction with rule-based
scheduling. All data is fictional and the project is for demonstration only.

## What it does

1. Generates synthetic examples for training a delay-risk classifier.
2. Trains a scikit-learn `DecisionTreeClassifier`.
3. Estimates the probability that each order will be late.
4. Checks which machines are compatible with each order.
5. Scores feasible order-machine pairs and builds a schedule.

## Agent scoring rule

For each feasible order-machine pair:

`score = 2.0 * priority + 5.0 * predicted_delay_risk - 0.15 * machine_start_time`

The agent favours higher-priority orders, orders with greater predicted delay
risk, and machines that become available sooner. The weights are currently
defined in `ProductionAgent.choose_action()`.

## Limitation

The training labels are generated using a simple illustrative rule. They do
not come from real factory records. Therefore, the model's predicted
probabilities are demonstration outputs, not validated estimates of real
production delays. This is an educational prototype, not an industrial
production controller.

## Requirements

Python 3.9+ is recommended.

```bash
pip install pandas scikit-learn
python production_order_agent.py
```
