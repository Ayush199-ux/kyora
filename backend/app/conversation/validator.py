import re


class SummaryValidator:
    """
    Validates conversation summaries before storing them.
    """

    MIN_LENGTH = 30
    MAX_LENGTH = 1000

    def validate(
        self,
        summary: str,
    ) -> tuple[bool, str]:
        """
        Validate a generated summary.

        Returns:
            (is_valid, reason)
        """

        summary = summary.strip()

        if not summary:
            return False, "Summary is empty."

        if len(summary) < self.MIN_LENGTH:
            return False, "Summary is too short."

        if len(summary) > self.MAX_LENGTH:
            return False, "Summary is too long."

        if re.search(r"(?im)^user:", summary):
            return False, "Contains user dialogue."

        if re.search(r"(?im)^assistant:", summary):
            return False, "Contains assistant dialogue."

        if "```" in summary:
            return False, "Contains code block."

        return True, "Valid summary."