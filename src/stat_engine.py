"""
Statistical Engine Module
------------------------
This module defines the StatEngine class, which computes fundamental
statistical measures from scratch using pure Python.

Constraints followed:
- Only standard libraries used (math, typing)
- No numpy, pandas, or statistics

Features:
- Data cleaning & validation
- Central tendency: mean, median, mode
- Dispersion: variance, standard deviation
- Outlier detection
- Robust error handling
"""

from typing import List, Union
import math


class StatEngine:
    """
    A class for computing descriptive statistics from raw numerical data.
    """

    def __init__(self, data: Union[List, tuple]):
        """
        Initialize the StatEngine with raw data.

        Steps:
        1. Validate input type
        2. Clean the data (ensure all values are numeric)
        3. Prevent empty dataset issues
        """

        # Clean and validate data
        self.data = self._clean_data(data)

        # Prevent division errors later (e.g., mean, variance)
        if len(self.data) == 0:
            raise ValueError("Error: Data list is empty after cleaning.")

    # -------------------------------------------------
    # INTERNAL HELPER METHOD (DATA CLEANING)
    # -------------------------------------------------

    def _clean_data(self, data):
        """
        Ensures that the dataset contains only numeric values.

        Raises:
        - TypeError if non-numeric data is found
        - TypeError if input is not list/tuple
        """

        # Check if input is list or tuple
        if not isinstance(data, (list, tuple)):
            raise TypeError("Input must be a list or tuple.")

        cleaned = []

        # Iterate through each item and validate type
        for item in data:
            if isinstance(item, (int, float)):
                cleaned.append(item)
            else:
                # Immediately stop if invalid data is found
                raise TypeError(f"Invalid data type detected: {item}")

        return cleaned

    # -------------------------------------------------
    # CENTRAL TENDENCY METHODS
    # -------------------------------------------------

    def get_mean(self) -> float:
        """
        Calculate the mean (average).

        Formula:
        mean = sum(data) / len(data)
        """
        return sum(self.data) / len(self.data)

    def get_median(self) -> float:
        """
        Calculate the median.

        Steps:
        1. Sort the data
        2. Find the middle index
        3. If odd → return middle value
        4. If even → average of two middle values
        """

        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2

        # Odd number of elements
        if n % 2 == 1:
            return sorted_data[mid]

        # Even number of elements
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2

    def get_mode(self):
        """
        Calculate the mode(s).

        Requirements:
        - Return all modes if multiple values have same highest frequency
        - Return message if all values are unique
        """

        freq = {}

        # Count frequency of each value
        for num in self.data:
            freq[num] = freq.get(num, 0) + 1

        max_count = max(freq.values())

        # If all values appear once
        if max_count == 1:
            return "No mode (all values are unique)"

        # Extract all values with highest frequency
        modes = [key for key, value in freq.items() if value == max_count]

        return modes

    # -------------------------------------------------
    # DISPERSION METHODS
    # -------------------------------------------------

    def get_variance(self, is_sample: bool = True) -> float:
        """
        Calculate variance.

        Steps:
        1. Compute mean
        2. Compute squared differences (x - mean)^2
        3. Sum them
        4. Divide by:
           - n (population variance)
           - n - 1 (sample variance, Bessel's correction)

        Parameters:
        - is_sample (bool): True for sample variance, False for population
        """

        n = len(self.data)
        mean = self.get_mean()

        # Step 2: squared differences
        squared_diffs = [(x - mean) ** 2 for x in self.data]

        # Sample variance
        if is_sample:
            if n < 2:
                raise ValueError("Sample variance requires at least 2 data points.")
            return sum(squared_diffs) / (n - 1)

        # Population variance
        return sum(squared_diffs) / n

    def get_standard_deviation(self, is_sample: bool = True) -> float:
        """
        Calculate standard deviation.

        Formula:
        std = sqrt(variance)
        """

        variance = self.get_variance(is_sample)
        return math.sqrt(variance)

    # -------------------------------------------------
    # OUTLIER DETECTION
    # -------------------------------------------------

    def get_outliers(self, threshold: float = 2):
        """
        Detect outliers based on standard deviation.

        Logic:
        A value is an outlier if:
        |x - mean| > threshold * std_dev

        Parameters:
        - threshold: number of standard deviations

        Returns:
        - List of outlier values
        """

        mean = self.get_mean()
        std_dev = self.get_standard_deviation()

        outliers = [
            x for x in self.data
            if abs(x - mean) > threshold * std_dev
        ]

        return outliers
