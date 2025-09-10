from .policies import LuhnPolicy

class NumberValidator:
    def __init__(self, policies=None):
        self.policy = LuhnPolicy()

    def is_valid(self, number: str) -> bool:
        return self.policy.is_valid(number)
