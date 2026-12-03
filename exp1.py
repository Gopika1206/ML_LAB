import statistics

# Input array elements
data = list(map(int, input("Enter numbers : ").split()))

# Central Tendency Measures
mean = statistics.mean(data)
median = statistics.median(data)
mode = statistics.multimode(data)

# Measures of Dispersion
variance = statistics.variance(data) if len(data) > 1 else 0
std_dev = statistics.stdev(data) if len(data) > 1 else 0

# Basic Operations
total = sum(data)
maximum = max(data)
minimum = min(data)

# Display results
print("Total =", total)
print("Maximum =", maximum)
print("Minimum =", minimum)
print("Mean =", mean)
print("Median =", median)
print("Mode =", mode)
print("Variance =", variance)
print("Standard Deviation =", std_dev)