"""Shared Encoder.

A transformer-based encoder that processes input data to extract general features applicable to all tasks.
"""

from multi_task_fine_tuning.components.shared_encoder.adapter import ROLE, build
from multi_task_fine_tuning.components.shared_encoder.config import CONFIG, SharedEncoderConfig
from multi_task_fine_tuning.components.shared_encoder.errors import SharedEncoderError
from multi_task_fine_tuning.components.shared_encoder.service import SharedEncoderService

__all__ = ["CONFIG", "ROLE", "build", "SharedEncoderConfig", "SharedEncoderError", "SharedEncoderService"]
