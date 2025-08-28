# Smart Urban Mobility AI (Starter Template)

An end-to-end reference project that combines **ML demand forecasting**, **operations research (VRP/LP)**,
**graph algorithms**, and a **chatbot + LLM explainer** for urban mobility optimization.

> This is a *starter* repo with runnable examples and placeholders for your data and API keys.
> Extend each module to your needs.

## Modules
- `ml_models/` — Demand forecasting (Python) + statistical baseline (R).
- `optimization/` — OR-Tools VRP, PuLP LP demo, Pyomo model, and a Gurobi hook.
- `graph_algorithms/` — C++ Dijkstra (build instructions included).
- `chatbot/` — Minimal Rasa bot for user Q&A.
- `llm_integration/` — Llama/Mistral/Qwen interface placeholders.
- `dashboard/` — Simple CLI/plots for demand & optimization results.
- `data/` — Sample toy datasets (replace with GTFS/real data).
- `main.py` — Orchestrates the workflow.

## Quickstart
```bash
# 1) Create venv & install deps
python -m venv .venv && . .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2) Run a tiny end-to-end demo
python main.py
```

### Build C++ Dijkstra
```bash
cd graph_algorithms
g++ -O2 -std=c++17 dijkstra.cpp -o dijkstra
./dijkstra
```

### R components
Install R and required packages, then run:
```r
# In R
install.packages(c('forecast', 'ggplot2'))
source('ml_models/traffic_flow_model.R')
```

### Rasa chatbot (optional)
```bash
# from repo root
# 1) Install Rasa (see version in requirements.txt)
rasa train
rasa shell
```

### Notes on Commercial Solvers
Gurobi/CPLEX require licenses. The repo includes a small example that **only runs if GUROBI is installed**.
You can use OR-Tools/PuLP/Pyomo (open-source) as defaults.

## License
MIT
