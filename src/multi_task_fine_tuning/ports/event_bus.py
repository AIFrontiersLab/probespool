"""Event publication port."""

from __future__ import annotations

from typing import Callable, Protocol

from multi_task_fine_tuning.kernel.events import DomainEvent


class EventBus(Protocol):
    def publish(self, event: DomainEvent) -> None: ...

    def subscribe(self, name: str, handler: Callable[[DomainEvent], None]) -> None: ...
