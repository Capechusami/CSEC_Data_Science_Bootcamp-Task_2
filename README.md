# 📊 Statistical Engine

A clean, educational Python project that implements core descriptive statistics from scratch and includes a Monte Carlo simulation example.

## 🚀 Project Overview

This repository provides a lightweight statistical toolkit using pure Python (no `numpy`, `pandas`, or `statistics` for core calculations).

It includes:
- A reusable `StatEngine` class for central tendency and dispersion metrics.
- Outlier detection using standard deviation thresholds.
- A Monte Carlo simulation for server crash probability.
- A unit test suite validating key statistical behavior and edge cases.

## 🧠 Mathematical Logic

### Variance Formula

For a dataset $x_1, x_2, \dots, x_n$ with mean $\mu$:

Population variance:

$$
\sigma^2 = \frac{\sum_{i=1}^{n}(x_i - \mu)^2}{n}
$$

Sample variance (Bessel's correction):

$$
s^2 = \frac{\sum_{i=1}^{n}(x_i - \mu)^2}{n-1}
$$

Implementation detail:
- `get_variance(is_sample=True)` computes sample variance.
- `get_variance(is_sample=False)` computes population variance.

### Median: Even vs Odd Constraint

The dataset is sorted first.
- If length is odd, median is the middle value.
- If length is even, median is the average of the two middle values.

Formally:

$$
	ext{median}=
\begin{cases}
x_{(n+1)/2}, & n \text{ odd} \\
\frac{x_{n/2}+x_{n/2+1}}{2}, & n \text{ even}
\end{cases}
$$

## 🗂️ Repository Structure (Folders + Code Files)

```text
statistical_engine/
├── data/
│   └── sample_salaries.json
├── src/
│   ├── __init__.py
│   ├── monte_carlo.py
│   └── stat_engine.py
├── tests/
│   ├── __init__.py
│   └── test_stat_engine.py
├── main.py
└── README.md
```

### File-by-file guide

- `main.py`
	Runs demonstrations for Monte Carlo crash simulation, sample salary loading, and statistical analysis using `StatEngine`.

- `src/stat_engine.py`
	Core `StatEngine` implementation:
	- Input cleaning and validation
	- Mean, median, mode
	- Variance and standard deviation (sample/population)
	- Outlier detection

- `src/monte_carlo.py`
	Contains `simulate_crashes(days)` to estimate crash probability from repeated random trials.

- `tests/test_stat_engine.py`
	Unit tests for:
	- Mean and median on odd/even datasets
	- Empty list error handling
	- Known-value standard deviation check

- `data/sample_salaries.json`
	Example dataset used by the demo script.

- `src/__init__.py` and `tests/__init__.py`
	Package markers for module organization.

## ⚙️ Setup Instructions

### 1) Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd statistical_engine
```

### 2) (Optional) Create and activate a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3) Run the project demo

```bash
python main.py
```

## 🧪 Testing

Run the test suite from the project root:

```bash
python tests/test_stat_engine.py
```

Alternative using unittest discovery:

```bash
python -m unittest discover -s tests
```

Expected success output includes:
- `Ran 7 tests ...`
- `OK`

## ✅ Acceptance Criteria Checklist

- [x] Computes mean correctly for odd-length lists.
- [x] Computes mean correctly for even-length lists.
- [x] Computes median correctly for odd-length lists.
- [x] Computes median correctly for even-length lists.
- [x] Passes empty list handling (raises `ValueError` for mean/median use on empty data).
- [x] Implements sample variance vs population variance via `is_sample` parameter.
- [x] Computes standard deviation from variance correctly.
- [x] Includes robust type validation for non-numeric and invalid input container types.
- [x] Includes Monte Carlo simulation component for probabilistic modeling practice.

## 👨‍💻 Author Notes

This project is structured to be clear, testable, and beginner-friendly for data science/statistics bootcamp learning while still following clean-code practices.
