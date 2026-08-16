import re


class SummaryCleaner:
    """
    Cleans AI-generated conversation summaries.
    """

    def clean(
        self,
        summary: str,
    ) -> str:
        """
        Normalize the summary before storing it.
        """

        # Remove dialogue leakage
        summary = re.sub(
            r"(?im)^user:.*$",
            "",
            summary,
        )

        summary = re.sub(
            r"(?im)^assistant:.*$",
            "",
            summary,
        )

        # Remove markdown code blocks
        summary = re.sub(
            r"```.*?```",
            "",
            summary,
            flags=re.DOTALL,
        )

        # Remove extra blank lines
        summary = re.sub(
            r"\n\s*\n+",
            "\n",
            summary,
        )

        # Remove repeated spaces
        summary = re.sub(
            r"[ \t]+",
            " ",
            summary,
        )

        # Trim whitespace
        summary = summary.strip()

        return summary