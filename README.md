# Replenishment Planner - Submission Package

## Folder Structure
- `assignment_data_output.csv`: Complete calculated replenishment metrics file.
- `queries.sql`: Dedicated SQL schema and compliance queries.
- `replenishment_planner.py`: Reproducible Python script containing calculations.
- `README.md`: System assumptions and operational summaries.

## How to Run Your Code
1. Install requirements:
   ```bash
   pip install pandas numpy
   ```
2. Run the planner script:
   ```bash
   python replenishment_planner.py
   ```
3. A local SQLite database (`replenishment.db`) and a file named `assignment_data_output.csv` will be generated.

## Key Assumptions Made & Why
- **Anchor Start Date**: Assumed 2026-03-16 exactly as requested.
- **Rounding Rule**: Unconstrained demand was rounded UP to the nearest whole case to satisfy the safety target, but capped and rounded DOWN to fit within physical space limits.
- **Tonnage**: Deadweight treated as kilograms; tonnage converted to Metric Tons via dividing by 1000.
