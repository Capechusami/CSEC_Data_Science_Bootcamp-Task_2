# 📊 Statistical Engineering & Simulation

A clean, educational Python project that implements core descriptive statistics from scratch and demonstrates Monte Carlo simulation for applied probability.

## 🚀 Project Overview

This repository provides a lightweight Python toolkit for:

- Calculating mean, median, mode, variance, and standard deviation from scratch
- Handling even vs odd datasets for median computation
- Detecting outliers using standard deviation thresholds
- Simulating server crash probability using Monte Carlo methods
- Testing all statistical calculations with a robust unit test suite

It allows users to explore both deterministic statistics and probabilistic simulations in Python without relying on external libraries like NumPy or pandas.

## 🧠 Mathematical Logic

### Variance Formula

For a dataset $x_1, x_2, \dots, x_n$ with mean $\mu$:

- Population variance:

$$
\sigma^2 = \frac{\sum_{i=1}^{n}(x_i - \mu)^2}{n}
$$

- Sample variance (Bessel's correction):

$$
s^2 = \frac{\sum_{i=1}^{n}(x_i - \mu)^2}{n-1}
$$

Implementation detail:

- `get_variance(is_sample=True)` computes sample variance
- `get_variance(is_sample=False)` computes population variance

### Median (Even vs Odd Constraint)

- Odd-length dataset: median is the middle value
- Even-length dataset: median is the average of the two middle values

### Monte Carlo Simulation Logic

- Scenario: a server has a **4.5%** daily crash chance
- `simulate_crashes(days)` simulates crashes across a given number of days
- Simulated probability:

$$
	ext{Simulated Probability} = \frac{\text{Total Crashes}}{\text{Total Days}}
$$

As the number of simulated days increases, the estimated probability tends to converge toward the theoretical value (Law of Large Numbers).

⚠️ Caution: Using a small sample to predict yearly maintenance budgets can be misleading, because short-term randomness may not reflect long-term behavior.

## 🗂️ Repository Structure

```text
statistical_engine/
├── data/
│   └── sample_salaries.json
├── src/
│   ├── __init__.py
│   ├── stat_engine.py
│   └── monte_carlo.py
├── tests/
│   ├── __init__.py
│   └── test_stat_engine.py
├── main.py
└── README.md
```

### File Guide

- `main.py`: Demo entry point for Monte Carlo simulation and descriptive statistics
- `src/stat_engine.py`: Core `StatEngine` class with mean, median, mode, variance, standard deviation, and outlier detection
- `src/monte_carlo.py`: Monte Carlo server crash simulation
- `tests/test_stat_engine.py`: Unit tests for statistical correctness and edge cases
- `data/sample_salaries.json`: Example dataset
- `src/__init__.py` and `tests/__init__.py`: Package marker files

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/Capechusami/CSEC_Data_Science_Bootcamp-Task_2.git
cd statistical_engine
```

### 2. Optional: Create and Activate a Virtual Environment

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Run the Project Demo

```bash
python main.py
```

## 🧪 Testing

Run the test suite:

```bash
python tests/test_stat_engine.py
```

Alternative using unittest discovery:

```bash
python -m unittest discover -s tests
```

Expected output:

```text
Ran 7 tests ...
OK
```

## ✅ Acceptance Criteria Checklist

- [x] Computes mean correctly for odd-length lists
- [x] Computes mean correctly for even-length lists
- [x] Computes median correctly for odd-length lists
- [x] Computes median correctly for even-length lists
- [x] Passes empty list handling (raises `ValueError`)
- [x] Accurately calculates sample variance vs population variance
- [x] Computes standard deviation correctly
- [x] Includes type validation for invalid inputs
- [x] Includes Monte Carlo simulation for probabilistic modeling
