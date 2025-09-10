class LuhnPolicy:

   # Implements the Luhn algorithm validation policy.


    def is_valid(self, number: str) -> bool:
        """
        Validates the number using the Luhn algorithm.

        Steps:
        1. Remove spaces and dashes.
        2. Convert to digits.
        3. Starting from the right, double every second digit.
           - If the result is greater than 9, add the digits together (e.g., 16 -> 1+6 = 7).
        4. Sum all the digits.
        5. If the total ends in zero, the number is valid. Otherwise, invalid.
        """

        # Step 1: Sanitize input
        sanitized = number.replace(" ", "").replace("-", "")
        if not sanitized.isdigit():
            return False

        # Step 2: Convert to digits
        digits = [int(d) for d in sanitized]

        # Step 3: Apply Luhn transformation
        transformed = []
        for i, d in enumerate(reversed(digits)):  # rightmost index = 0
            if i % 2 == 1:  # every second digit
                doubled = d * 2
                if doubled > 9:
                    adjusted = sum(int(x) for x in str(doubled))  # add digits
                else:
                    adjusted = doubled
                transformed.append(adjusted)
            else:
                transformed.append(d)

        # Step 4: Calculate total sum
        total = sum(transformed)

        # Step 5: Final check (must end in zero)
        return str(total).endswith("0")
