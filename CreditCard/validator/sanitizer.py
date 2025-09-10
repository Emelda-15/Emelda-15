class InputSanitizer:
    def sanitize(self, raw: str) -> str:
        """Remove spaces and non-digit characters."""
        return "".join(filter(str.isdigit, raw))
