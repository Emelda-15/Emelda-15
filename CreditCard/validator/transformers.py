class DigitTransformer:
    def transform(self, number: str) -> list[int]:
        return [int(ch) for ch in number]
