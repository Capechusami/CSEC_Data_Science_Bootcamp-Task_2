from src.stat_engine import StatEngine


from src.monte_carlo import simulate_crashes
import json

# Simulation for different durations
simulation_days = [10, 1000, 100000]

print("Monte Carlo Simulation: Server Crash Probability\n")

for days in simulation_days:
    prob = simulate_crashes(days)
    print(f"Days: {days}, Simulated Crash Probability: {prob:.4f}")

# Optional: load and display sample salaries
with open("data/sample_salaries.json") as f:
    salaries = json.load(f)

print("\nSample Startup Salaries (50 extreme values):")
print(salaries)


data = [10, 20, 30, 40, 1000]

engine = StatEngine(data)

print("Mean:", engine.get_mean())
print("Median:", engine.get_median())
print("Mode:", engine.get_mode())
print("Variance:", engine.get_variance())
print("Standard Deviation:", engine.get_standard_deviation())
print("Outliers:", engine.get_outliers(threshold=2))