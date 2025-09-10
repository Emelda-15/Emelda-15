from validator.validator import NumberValidator

def main():
    validator = NumberValidator()
    print("💳 Credit Card Validator")
    print("Type 'exit' to quit.\n")

    while True:
        number = input("Enter credit card number: ").strip()
        if number.lower() == "exit":
            print("Goodbye 👋")
            break

        if validator.is_valid(number):
            print("✅ Valid card number!\n")
        else:
            print("❌ Invalid card number!\n")

if __name__ == "__main__":
    main()
