class StatisticsCalculator:
    """Encapsulates statistical computations on a list of integers."""

    def __init__(self, data):
        self.data = data

    def calculate_mean(self):
        return sum(self.data) / len(self.data)

    def calculate_median(self):
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2.0
        return float(sorted_data[mid])

    def calculate_mode(self):
        frequency = {}
        for value in self.data:
            frequency[value] = frequency.get(value, 0) + 1
        max_count = max(frequency.values())
        modes = sorted(k for k, v in frequency.items() if v == max_count)
        return modes, max_count

    def display_results(self):
        print("=" * 50)
        print("  Statistics Calculator (Python - Object-Oriented)")
        print("=" * 50)
        print()
        print(f"Input: {self.data}")
        print(f"Number of elements: {len(self.data)}")
        print()
        print("--- Results ---")
        print(f"Mean:   {self.calculate_mean():.2f}")
        print(f"Median: {self.calculate_median():.2f}")
        modes, count = self.calculate_mode()
        mode_str = ", ".join(str(m) for m in modes)
        print(f"Mode:   {mode_str} (appeared {count} time(s))")
        print()
        print("=" * 50)


if __name__ == "__main__":
    data = [4, 7, 2, 9, 1, 5, 7, 3, 7, 2, 8, 2, 6]
    calc = StatisticsCalculator(data)
    calc.display_results()
