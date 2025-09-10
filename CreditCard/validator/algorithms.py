class LuhnAlgorithm:
    def __init__(self, transformer, policy):
        self.transformer = transformer
        self.policy = policy

    def validate(self, number: str) -> bool:
        digits = self.transformer.transform(number)
        processed = self.policy.apply(digits)
        total = sum(processed)
        return total % 10 == 0
