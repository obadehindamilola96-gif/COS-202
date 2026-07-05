import sys

def clear_screen():
    # Prints blank lines to "clear" the interactive terminal view
    print("\n" * 20)

def calculator():
    clear_screen()
    print("=== COS202 MATHEMATICAL CALCULATOR ===")
    print("Available Operations: +, -, *, /, \\ (integer div), ^ (power), % (modulus)")
    print("Type 'C' to clear/restart or 'OFF' to exit.")
    print("======================================")
    
    try:
        # Get the initial number
        num1_input = input("Enter first number: ").strip()
        if num1_input.upper() == 'OFF':
            print("Turning off. Goodbye!")
            sys.exit()
        elif num1_input.upper() == 'C':
            return calculator()
        
        current_val = float(num1_input)

        while True:
            op = input(f"[{current_val}] Enter operator (+, -, *, /, \\, ^, %, C, OFF): ").strip()
            
            if op.upper() == 'OFF':
                print("Turning off. Goodbye!")
                sys.exit()
            if op.upper() == 'C':
                print("\n--- Calculator Cleared ---")
                return calculator()
            
            if op not in ['+', '-', '*', '/', '\\', '^', '%']:
                print("Invalid operator! Try again.")
                continue

            num2_input = input("Enter next number: ").strip()
            if num2_input.upper() == 'OFF':
                print("Turning off. Goodbye!")
                sys.exit()
            if num2_input.upper() == 'C':
                print("\n--- Calculator Cleared ---")
                return calculator()
            
            next_num = float(num2_input)

            # Execution logic
            if op == '+':
                current_val += next_num
            elif op == '-':
                current_val -= next_num
            elif op == '*':
                current_val *= next_num
            elif op == '/':
                if next_num == 0:
                    print("Error: Division by zero!")
                    continue
                current_val /= next_num
            elif op == '\\':
                if next_num == 0:
                    print("Error: Division by zero!")
                    continue
                current_val //= next_num
            elif op == '^':
                current_val **= next_num
            elif op == '%':
                if next_num == 0:
                    print("Error: Division by zero!")
                    continue
                current_val %= next_num

            print(f"Result: {current_val}")

    except ValueError:
        print("Invalid number input. Restarting calculator...")
        return calculator()

if __name__ == "__main__":
    calculator()