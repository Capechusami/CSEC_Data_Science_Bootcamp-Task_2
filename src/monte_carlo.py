import random

def simulate_crashes(days: int) -> float:
    """
    Simulate server crashes over a number of days.
    
    Args:
        days (int): Number of days to simulate.
    
    Returns:
        float: Simulated probability of a crash.
    """
    crash_probability = 0.045  # 4.5% daily crash chance
    total_crashes = 0

    for _ in range(days):
        if random.random() < crash_probability:
            total_crashes += 1

    simulated_prob = total_crashes / days
    return simulated_prob