from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCostEstimateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCostEstimateError:
    def map(self, status_code: int, content: bytes) -> GetCostEstimateErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_cost_estimate_error_mapper: Final[ErrorMapper[GetCostEstimateErrorBody]] = _GetCostEstimateError()
