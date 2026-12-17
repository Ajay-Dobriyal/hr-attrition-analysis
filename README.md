# Workforce Attrition Analysis

Explore fictional, synthetic workforce data to understand attrition patterns across teams, tenure, satisfaction, and overtime. The project excludes protected characteristics and is descriptive: it does not rank or make decisions about individuals.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

The script writes team and tenure summaries plus a chart to `outputs/`. No real employee data is included.

## Analysis notes
Attrition rates are group-level summaries. Small groups can produce unstable rates, and the synthetic relationships do not establish causes. Use this analysis to formulate questions for fair, privacy-preserving retention research, not as an employment decision tool.
