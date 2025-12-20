def calculate_power(base, exponent):
    return base ** exponent

def main():
    print("Welcome to the Power Calculator!")
    
    # Get user input
    base = float(input("Enter the base number: "))
    exponent = int(input("Enter the power (n): "))
    
    # Calculate the power
    result = calculate_power(base, exponent)
    
    # Display the result
    print(f"{base} raised to the power of {exponent} is {result}")

if __name__ == "__main__":
    main()