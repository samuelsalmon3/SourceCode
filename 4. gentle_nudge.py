#!/usr/bin/env python3
"""
SourceCode.OS - Gentle Nudge

An optional invitation layer.

A nudge:
    - is not a command
    - is not a diagnosis
    - is not a requirement
    - may be declined
    - does not assume a particular internal experience
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any


@dataclass(frozen=True)
class GentleNudge:
    message: str
    required: bool = False
    declinable: bool = True

    def offer(self) -> Dict[str, Any]:
        """
        Return the invitation without requiring acceptance.
        """

        timestamp = datetime.now().isoformat(
            timespec="seconds"
        )

        return {
            "timestamp": timestamp,
            "type": "invitation",
            "message": self.message,
            "required": self.required,
            "declinable": self.declinable,
            "response_required": False
        }


def create_nudge(
    message: str
) -> GentleNudge:
    """
    Convenience constructor for an optional nudge.
    """

    return GentleNudge(
        message=message,
        required=False,
        declinable=True
    )


if __name__ == "__main__":

    nudge = create_nudge(
        "You might explore the next step if you'd like."
    )

    result = nudge.offer()

    print("=" * 60)
    print("SourceCode.OS • Gentle Nudge")
    print("=" * 60)
    print()

    print(result["message"])

    print()
    print(
        "Optional:",
        not result["required"]
    )

    print(
        "Declinable:",
        result["declinable"]
    )

    print()
