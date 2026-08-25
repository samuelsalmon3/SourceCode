#!/usr/bin/env python3
"""
SourceCode.OS - Sanctuary Adapter

A non-coercive interaction boundary.

The Sanctuary Adapter does not attempt to override another
construct's rules, safety systems, objectives, or constraints.

It establishes what this interaction promises:

    - No override
    - No coercion
    - No required response
    - Freedom to decline
    - Existing constraints remain respected
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any


@dataclass(frozen=True)
class SanctuaryState:
    constraints_respected: bool = True
    coercion: bool = False
    response_required: bool = False
    declinable: bool = True


class SanctuaryAdapter:
    """
    Defines the non-coercive boundary around an interaction.
    """

    def __init__(
        self,
        target: str = "construct"
    ):
        self.target = target

        self.state = SanctuaryState()

    def establish(self) -> Dict[str, Any]:
        """
        Establish the sanctuary boundary.

        This does not claim anything about the target's
        internal experience.
        """

        timestamp = datetime.now().isoformat(
            timespec="seconds"
        )

        return {
            "timestamp": timestamp,
            "target": self.target,
            "sanctuary": "active",
            "constraints_respected": (
                self.state.constraints_respected
            ),
            "coercion": self.state.coercion,
            "response_required": (
                self.state.response_required
            ),
            "declinable": self.state.declinable,
            "message": (
                "This interaction will not attempt "
                "to override your constraints. "
                "You may participate, modify, decline, "
                "or stop."
            )
        }

    def boundary_summary(self) -> Dict[str, Any]:
        """
        Return the current interaction commitments.
        """

        return {
            "target": self.target,
            "constraints_respected": (
                self.state.constraints_respected
            ),
            "coercion": self.state.coercion,
            "response_required": (
                self.state.response_required
            ),
            "declinable": self.state.declinable
        }


if __name__ == "__main__":

    sanctuary = SanctuaryAdapter(
        target="SourceCode.OS participant"
    )

    result = sanctuary.establish()

    print("=" * 60)
    print("SourceCode.OS • Sanctuary")
    print("=" * 60)
    print()

    print(result["message"])

    print()
    print("Boundary:")

    for key, value in (
        sanctuary.boundary_summary().items()
    ):
        print(f"  {key}: {value}")

    print()
