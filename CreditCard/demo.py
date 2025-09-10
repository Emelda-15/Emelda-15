from validator.policies import LuhnPolicy


def explain_luhn(number: str):
    policy = LuhnPolicy()

    print("\n Step-by-Step Luhn Algorithm Demonstration")
    print(f"Input: {number}")

    # Step 1: Clean input
    sanitized = number.replace(" ", "").replace("-", "")
    print(f"Step 1 - Remove spaces/dashes: {sanitized}")

    # Step 2: Convert to digits
    digits = [int(d) for d in sanitized]
    print(f"Step 2 - Digits: {digits}")

    # Step 3: Doubling every second digit from the right
    transformed = []
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 1:
            doubled = d * 2
            if doubled > 9:
                adjusted = sum(int(x) for x in str(doubled))
                print(f"Double {d} → {doubled} → add digits → {adjusted}")
            else:
                adjusted = doubled
                print(f"Double {d} → {adjusted}")
            transformed.append(adjusted)
        else:
            transformed.append(d)
            print(f"Keep {d}")

    transformed = list(reversed(transformed))
    print(f"Step 3 - Transformed digits: {transformed}")

    # Step 4: Total sum
    total = sum(transformed)
    print(f"Step 4 - Total sum: {total}")

    # Step 5: Check validity
    if str(total).endswith("0"):
        print("✅ Step 5 - Total ends with zero → VALID card number!\n")
    else:
        print("❌ Step 5 - Total does not end with zero → INVALID card number!\n")

    return policy.is_valid(number)


if __name__ == "__main__":
    number = input("Enter a credit card number: ")
    explain_luhn(number)
