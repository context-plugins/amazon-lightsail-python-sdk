from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachInstancesToLoadBalancerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachInstancesToLoadBalancerError:
    def map(self, status_code: int, content: bytes) -> AttachInstancesToLoadBalancerErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_instances_to_load_balancer_error_mapper: Final[
    ErrorMapper[AttachInstancesToLoadBalancerErrorBody]
] = _AttachInstancesToLoadBalancerError()
