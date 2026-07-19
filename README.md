# Replenishment Planner 

## Folder Structure
- `assignment_data_output.csv`: Complete calculated replenishment metrics file.
- `queries.sql`: Dedicated SQL schema and compliance queries.
- `replenishment_planner.py`: Reproducible Python script containing calculations.
- `README.md`: System assumptions and operational summaries.

Key Assumptions Made 
- **Anchor Start Date**: Assumed 2026-03-16 exactly as requested.
- **Rounding Rule**: Unconstrained demand was rounded UP to the nearest whole case to satisfy the safety target, but capped and rounded DOWN to fit within physical space limits.
- **Tonnage**: Deadweight treated as kilograms; tonnage converted to Metric Tons via dividing by 1000.
