"""Static configuration for the Shared Encoder component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SharedEncoderConfig:
    name: str = "shared_encoder"
    display_name: str = 'Shared Encoder'
    role: str = "score"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'A transformer-based encoder that processes input data to extract general features applicable to all tasks.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = True


CONFIG = SharedEncoderConfig()
