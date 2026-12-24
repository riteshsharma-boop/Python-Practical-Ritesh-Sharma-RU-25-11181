# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 1
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_armstrong(n):
    digits = str(abs(n))
    power = len(digits)
    return sum(int(d) ** power for d in digits) == abs(n)

def is_palindrome(n):
    s = str(abs(n))
    return s == s[::-1]

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)

def print_pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def main():
    while True:
        print("\n--- Number Theory & Pattern Suite ---")
        print("1. Prime Check & Prime Factors")
        print("2. Armstrong & Palindrome Check")
        print("3. GCD & LCM Calculation")
        print("4. Numeric Pyramid Pattern")
        print("5. Future Feature (Placeholder)")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()
        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("Invalid choice! Please try again.")
            continue

        if choice == "6":
            print("Exiting program.")
            break
        elif choice == "5":
            pass  # Placeholder for a future option
            print("This option is reserved for future updates.")
        elif choice == "1":
            try:
                num = int(input("Enter a positive integer: "))
                if num < 1:
                    print("Please enter a number >= 1.")
                    continue
                print(f"{num} is Prime: {is_prime(num)}")
                print(f"Prime factors of {num}: {prime_factors(num)}")
            except ValueError:
                print("Invalid input! Enter an integer.")
        elif choice == "2":
            try:
                num = int(input("Enter an integer: "))
                print(f"{num} is Armstrong: {is_armstrong(num)}")
                print(f"{num} is Palindrome: {is_palindrome(num)}")
            except ValueError:
                print("Invalid input! Enter an integer.")
        elif choice == "3":
            try:
                a = int(input("Enter first integer: "))
                b = int(input("Enter second integer: "))
                print(f"GCD({a}, {b}) = {gcd(a, b)}")
                print(f"LCM({a}, {b}) = {lcm(a, b)}")
            except ValueError:
                print("Invalid input! Enter integers.")
        elif choice == "4":
            try:
                rows = int(input("Enter number of rows: "))
                if rows < 1:
                    print("Rows must be >= 1.")
                    continue
                print_pyramid(rows)
            except ValueError:
                print("Invalid input! Enter an integer.")

if __name__ == "__main__":
    main()
