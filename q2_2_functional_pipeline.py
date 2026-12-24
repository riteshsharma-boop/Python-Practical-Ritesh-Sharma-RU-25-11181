# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 2
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

operation_count = 0  # Global variable

def track_op():
    global operation_count
    operation_count += 1

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(lst):
    return 0 if not lst else lst[0] + recursive_sum(lst[1:])

def binary_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)

def data_pipeline(numbers, discount_rate=0.10):
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * (1 - discount_rate), 2), non_negative))
    squares = list(map(lambda x: x ** 2, evens))
    return non_negative, evens, discounted, squares

def main():
    while True:
        print(f"\n--- Functional & Recursive Toolkit (Ops: {operation_count}) ---")
        print("1. Factorial & Fibonacci")
        print("2. Recursive Sum & Binary Search")
        print("3. Data Transformation Pipeline (lambda/filter/map)")
        print("4. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            n = int(input("Enter non-negative integer n: "))
            print(f"Factorial({n}) = {factorial(n)}")
            print(f"Fibonacci series ({n} terms):", [fibonacci(i) for i in range(n)])
            track_op()
        elif choice == "2":
            nums = list(map(int, input("Enter space-separated integers: ").split()))
            print("Recursive Sum:", recursive_sum(nums))
            sorted_nums = sorted(nums)
            target = int(input("Enter target to search: "))
            idx = binary_search(sorted_nums, target)
            print(f"Sorted list: {sorted_nums} | Index of {target}: {idx}")
            track_op()
        elif choice == "3":
            nums = list(map(float, input("Enter space-separated numbers (include negatives): ").split()))
            rate = float(input("Enter discount rate (e.g., 0.15): ") or 0.10)
            nn, ev, disc, sq = data_pipeline(nums, discount_rate=rate)
            print("Non-negative:", nn)
            print("Evens       :", ev)
            print("Discounted  :", disc)
            print("Even Squares:", sq)
            track_op()
        elif choice == "4":
            print(f"Total operations executed: {operation_count}")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
