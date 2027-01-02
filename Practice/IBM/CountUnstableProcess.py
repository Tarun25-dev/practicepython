# You are given process limits recorded at different timestamps.

# A process is considered unstable if its limit both increases and decreases over the recorded timestamps.

# Your task is to count how many processes are unstable.

# Example 1
# Input:
# N = 3

# processes = [
#     [10, 20, 15, 25],
#     [5, 10, 15, 20],
#     [30, 25, 20, 15]
# ]


# Output:
# 1


# Explanation
# Let's examine each process.

# Process 1: [10, 20, 15, 25]
# - 10 → 20: Increase
# - 20 → 15: Decrease
# - 15 → 25: Increase
# Unstable
#  Both increase and decrease occur.

# Process 2: [5, 10, 15, 20]

# - Only increases.
# Stable
# Process 3: [30, 25, 20, 15]

# - Only decreases.
# Stable
# Therefore,

N = int(input("Enter N value: "))
processes = []

for i in range(N):
    arr = list(map(int, input().split()))
    processes.append(arr)

count = 0

for arr in processes:

    status = {
        "increase": False,
        "decrease": False
    }
    
    for i in range(len(arr)-1):
        if arr[i] > arr[i + 1]:
            status["increase"] = True
        elif arr[i] < arr[i + 1]:
            status["decrease"] = True

    if status["increase"] and status["decrease"]:
        count += 1

print(count)