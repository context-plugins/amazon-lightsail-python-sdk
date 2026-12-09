from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLoadBalancerTlsPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLoadBalancerTlsPoliciesError:
    def map(self, status_code: int, content: bytes) -> GetLoadBalancerTlsPoliciesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_load_balancer_tls_policies_error_mapper: Final[
    ErrorMapper[GetLoadBalancerTlsPoliciesErrorBody]
] = _GetLoadBalancerTlsPoliciesError()
