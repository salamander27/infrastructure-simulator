# AI Infrastructure Operational Decay Model (AIODM)

Developed by **Aureum Frontiers Research**. This analytical module evaluates microeconomic data center risks by modeling non-linear operational degradation vectors across frontier AI compute deployments.

## Core Purpose
Traditional digital infrastructure underwriting models assume flat infrastructure utility lines. `AIODM` provides discrete-event lifetime projections analyzing two critical real-world decay vectors:
1. **Physical Silicon Degradation:** Computes compounding Annual Failure Rates (AFR) resulting from 24/7 continuous thermal stress at high-density (700W+) compute draws.
2. **Inference Margin Compression:** Simulates structural market shifts where competitive pricing pressures (The Inference Treadmill) continuously compress unit revenue generated per token.

## Implementation Run
```bash
python3.9 operational_decay_model.py