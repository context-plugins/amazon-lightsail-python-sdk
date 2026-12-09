from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachInstancesToLoadBalancer2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachInstancesToLoadBalancer2Error:
    def map(self, status_code: int, content: bytes) -> AttachInstancesToLoadBalancer2ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_instances_to_load_balancer2_error_mapper: Final[
    ErrorMapper[AttachInstancesToLoadBalancer2ErrorBody]
] = _AttachInstancesToLoadBalancer2Error()
