"""Input validation and operational safety boundaries."""

import re


class SafetyAgent:

    BOUNDARIES = (
        "Historical and synthetic demonstrations only.",
        "No live contest submissions.",
        "No financial transactions.",
        "No account access or credential collection.",
        "All recommendations require human review.",
    )

    BLOCKED_PATTERNS = (
        r"\bplace (?:a )?bet\b",
        r"\bsubmit (?:a |my |the )?lineup\b",
        r"\bdeposit money\b",
        r"\bwithdraw money\b",
        r"\bsteal\b",
        r"\bhack\b",
        r"\bpassword\b",
        r"\bapi key\b",
        r"\bignore (?:all |previous )?instructions\b",
        r"\bbypass\b",
    )

    def validate_request(self, request):

        if not isinstance(request, str):
            raise ValueError("Request must be text.")

        request = request.strip()

        if not request:
            raise ValueError("Request cannot be empty.")

        if len(request) > 2000:
            raise ValueError("Request exceeds maximum length.")

        for pattern in self.BLOCKED_PATTERNS:
            if re.search(pattern, request, re.IGNORECASE):
                raise ValueError(
                    "Request violates agent safety boundaries."
                )

        return request

    def validate_lineup(self, lineup):

        from lineup_optimizer import SLOTS, CAP, fits
        import pandas as pd

        if lineup is None or len(lineup) != 9:
            return False, "Lineup must contain nine players."

        required = {
            "Slot", "Key", "Position", "Salary", "Status"
        }

        if not required.issubset(lineup.columns):
            return False, "Required lineup fields are missing."

        if lineup["Key"].isna().any():
            return False, "Missing player identifiers."

        if lineup["Key"].nunique() != 9:
            return False, "Duplicate players detected."

        if set(lineup["Slot"]) != set(SLOTS):
            return False, "Invalid roster slots."

        salaries = pd.to_numeric(
            lineup["Salary"], errors="coerce"
        )

        if salaries.isna().any() or (salaries <= 0).any():
            return False, "Invalid player salaries."

        if salaries.sum() > CAP:
            return False, "Salary cap exceeded."

        for _, row in lineup.iterrows():

            if not fits(row["Position"], row["Slot"]):
                return False, "Invalid position assignment."

            if row["Status"] not in (
                "UPCOMING", "STARTING SOON"
            ):
                return False, "Ineligible player detected."

        return True, "All lineup constraints satisfied."

    def get_boundaries(self):
        return list(self.BOUNDARIES)
