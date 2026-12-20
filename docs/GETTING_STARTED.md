# Getting started

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Run `pip install -e ".[dev]"` from the repository root.
4. Run `pytest` to verify installation.
5. Run `python examples/02_economics.py`.

Rates use decimals (0.08 = 8%). NPV expects time-zero cash flow as the first item. The project evaluator accepts initial investment separately and future cash flows as a list.
