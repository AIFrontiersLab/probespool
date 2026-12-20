"""Audit Recorder.

Writes a hash-chainable audit record for every run, including denials and degradations.
"""

from multi_task_fine_tuning.components.audit_recorder.adapter import ROLE, build
from multi_task_fine_tuning.components.audit_recorder.config import CONFIG, AuditRecorderConfig
from multi_task_fine_tuning.components.audit_recorder.errors import AuditRecorderError
from multi_task_fine_tuning.components.audit_recorder.service import AuditRecorderService

__all__ = ["CONFIG", "ROLE", "build", "AuditRecorderConfig", "AuditRecorderError", "AuditRecorderService"]
