# Trading Framework & Data Audit

A modular Python framework designed for multi-source market data ingestion, institutional-grade data auditing, and regime-based algorithmic backtesting.

Project Overview
This project bridges the gap between raw financial data and actionable trading intelligence. It features a custom Data Pipeline that synchronizes retail and institutional data sources into a local MySQL environment to perform a rigorous Data Purity Audit before executing HMM-GARCH regime-based backtests.

Technical Stack
- Languages: Python (Pandas, NumPy, Scikit-learn, arch, hmmlearn), SQL (MySQL).
- Architecture: Modular ETL Pipeline, Relational Database Management (DBeaver).
- Data Sources: Yahoo Finance, MetaTrader 5 (MT5), EODHD (Institutional Baseline).

📊 Key Engineering Features

 1. Multi-Source Ingestion Pipeline:
Engineered an automated pipeline to extract and normalize data across disparate protocols:
- EODHD: REST API integration for high-fidelity benchmarks.
- MT5: Terminal-level integration for high-frequency intraday data.
- Yahoo Finance: Web-wrapped extraction for historical daily context.

 2. The Data Accuracy Audit and Regime Analysis: 
To ensure Accuracy, I developed a validation suite comparing retail streams against EODHD benchmarks using:
- Pearson Correlation: Validated directional accuracy (Target: >0.999).
- RMSE & MAE: Quantified price discrepancies and outlier penalties.
- Volatility Variance: Monitored log-return standard deviation to ensure GARCH model reliability.

 3. HMM-GARCH Regime Modeling:
Implemented a dual-model strategy for market navigation:
- GARCH (1,1): Dynamic volatility estimation for stop-loss placement.
- Hidden Markov Model (HMM): Latent market regime detection to filter high-probability trade windows.

📂 Repository Structure
- `data_pipeline/`: Modular extraction scripts with precise time-windowing.
- `database/`: Schema normalization and SQLAlchemy engine logic.
- `models/`: Statistical modeling for regime detection and volatility.
- `analysis/`: Data audit metrics and the final backtesting experimental suite.

Security & Reproducibility
- All sensitive API keys and DB credentials are managed via environment variables (redacted in this public version).

- Integrated local MySQL storage ensures 100% reproducibility of backtesting experiments.
