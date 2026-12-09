from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachInstancesFromLoadBalancer2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachInstancesFromLoadBalancer2Error:
    def map(self, status_code: int, content: bytes) -> DetachInstancesFromLoadBalancer2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_instances_from_load_balancer2_error_mapper: Final[
    ErrorMapper[DetachInstancesFromLoadBalancer2ErrorBody]
] = _DetachInstancesFromLoadBalancer2Error()
