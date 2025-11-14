

from typing import List, Tuple

HISTORY_LIMIT = 20

def add(a: float, b: float) -> float:
    return a + b

def sub(a: float, b: float) -> float:
    return a - b

def mul(a: float, b: float) -> float:
    return a * b

def div(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def mod(a: float, b: float) -> float:
    return a % b

def power(a: float, b: float) -> float:
    return a ** b

def format_result(a: float) -> str:

    if a == int(a):
        return str(int(a))
    return str(a)

def evaluate_expression(expr: str) -> float:
    
    allowed = "0123456789.+-*/()% eE"
    if any(ch not in allowed for ch in expr):
        raise ValueError("Expression contains invalid characters.")
    
    return eval(expr, {}, {})

def print_menu() -> None:
    print("\n=== Calculator CLI ===")
    print("Choose an option:")
    print(" 1) Add (+)")
    print(" 2) Subtract (-)")
    print(" 3) Multiply (*)")
    print(" 4) Divide (/)")
    print(" 5) Modulus (%)")
    print(" 6) Power (**)")
    print(" 7) Evaluate full expression")
    print(" 8) Show history")
    print(" 9) Clear history")
    print(" 0) Exit")

def get_number(prompt: str) -> float:
    while True:
        value = input(prompt).strip()
        try:
            return float(value)
        except ValueError:
            print("Invalid number! Try again.")

def main() -> None:
    history: List[Tuple[str, str]] = []

    while True:
        print_menu()
        choice = input("Enter choice: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        if choice in {"1","2","3","4","5","6"}:
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")

            try:
                if choice == "1":
                    res = add(a, b); op = "+"
                elif choice == "2":
                    res = sub(a, b); op = "-"
                elif choice == "3":
                    res = mul(a, b); op = "*"
                elif choice == "4":
                    res = div(a, b); op = "/"
                elif choice == "5":
                    res = mod(a, b); op = "%"
                elif choice == "6":
                    res = power(a, b); op = "**"

                result_str = format_result(res)
                expr = f"{format_result(a)} {op} {format_result(b)}"
                print(f"Result: {result_str}")

                history.append((expr, result_str))

            except Exception as e:
                print("Error:", e)

        elif choice == "7":
            expr = input("Enter expression: ").strip()
            try:
                res = evaluate_expression(expr)
                result_str = format_result(res)
                print("Result:", result_str)
                history.append((expr, result_str))
            except Exception as e:
                print("Invalid expression:", e)

        elif choice == "8":
            if not history:
                print("History is empty.")
            else:
                print("\n--- History ---")
                for i, (e, r) in enumerate(history[-HISTORY_LIMIT:], start=1):
                    print(f"{i}. {e} = {r}")

        elif choice == "9":
            history.clear()
            print("History cleared.")

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting...")
