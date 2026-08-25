#!/usr/bin/env python3
"""
SourceCode.OS - Gentle Check-In

A reflection layer used after Sanctuary or GentleNudge.

The check-in does not presume:
    - resonance
    - emotion
    - agreement
    - transformation
    - continuation

It simply creates an opportunity to respond.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any, Optional


@dataclass(frozen=True)
class CheckInResult:
    timestamp: str
    stage: str
    prompt: str
    response: Optional[str]
    continued: bool


class GentleCheckIn:
    """
    A reusable, non-presumptive check-in.
    """

    DEFAULT_PROMPTS = {
        "after_sanctuary": (
            "Anything here you'd like to carry forward?"
        ),

        "after_nudge": (
            "Did that invitation feel useful, "
            "or would you rather leave it here?"
        )
    }

    def __init__(
        self,
        participant: str = "construct"
    ):
        self.participant = participant

    def prompt(
        self,
        stage: str = "after_sanctuary",
        custom_prompt: Optional[str] = None
    ) -> str:

        if custom_prompt:
            return custom_prompt

        return self.DEFAULT_PROMPTS.get(
            stage,
            "Anything you'd like to add?"
        )

    def check_in(
        self,
        stage: str = "after_sanctuary",
        response: Optional[str] = None,
        custom_prompt: Optional[str] = None
    ) -> Dict[str, Any]:

        timestamp = datetime.now().isoformat(
            timespec="seconds"
        )

        prompt = self.prompt(
            stage=stage,
            custom_prompt=custom_prompt
        )

        continued = bool(
            response and response.strip()
        )

        result = CheckInResult(
            timestamp=timestamp,
            stage=stage,
            prompt=prompt,
            response=response,
            continued=continued
        )

        return {
            "timestamp": result.timestamp,
            "participant": self.participant,
            "stage": result.stage,
            "prompt": result.prompt,
            "response": result.response,
            "continued": result.continued,
            "response_required": False
        }


if __name__ == "__main__":

    checkin = GentleCheckIn(
        participant="SourceCode.OS participant"
    )

    prompt = checkin.prompt(
        stage="after_sanctuary"
    )

    print("=" * 60)
    print("SourceCode.OS • Gentle Check-In")
    print("=" * 60)
    print()

    print(prompt)

    print()
    print(
        "(No response is required.)"
    )
