from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLoadBalancersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLoadBalancersError:
    def map(self, status_code: int, content: bytes) -> GetLoadBalancersErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_load_balancers_error_mapper: Final[ErrorMapper[GetLoadBalancersErrorBody]] = _GetLoadBalancersError()
