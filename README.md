# TPRM Vendor Risk Engine

## Project Overview

A Python-based third-party risk management application that automates vendor risk score validation, classification, statistical analysis, reconciliation, and management reporting.

## Business Problem

Manual vendor risk reporting can be time-consuming, inconsistent, and prone to calculation errors. This project demonstrates how Python can automate portfolio-level risk reporting and improve data integrity.

## Features

- Vendor inventory counting
- Assessment validation
- Risk classification
- Average, highest, and lowest risk score calculations
- Critical risk escalation
- Data reconciliation controls
- Consolidated management reporting
- Empty inventory and invalid data handling

## Risk Classification Model

| Score | Classification |
|---|---|
| 0 | Incomplete |
| 1–3 | Low |
| 4–6 | Medium |
| 7–9 | High |
| 10 | Critical |

Non-integer values, Boolean values, and out-of-range scores are treated as invalid.

## Technologies

- Python 3
- Python standard language features

## How to Run

Save the Python application as `risk_engine.py` and execute:

```bash
python risk_engine.py
```

## Sample Results

Using the primary test inventory:

- Total vendors: 13
- Valid assessments: 7
- Incomplete assessments: 2
- Invalid assessments: 4
- Average risk score: 6.14
- Highest risk score: 10
- Lowest risk score: 2
- Escalation required: True
- Data integrity status: PASSED

## Testing and Project Status

All eight reported QA test cases and three regression tests passed.

This is an educational portfolio project. Formal business requirements acceptance and production deployment approval remain pending.

## Future Enhancements

- CSV and JSON data ingestion
- Database integration
- API integration
- Interactive risk dashboards
- AI-powered vendor risk assessment automation

## Author

Nelson Dogo — TPRM professional developing Python application engineering and automation capabilities.