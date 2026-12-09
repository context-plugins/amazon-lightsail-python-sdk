from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SendContactMethodVerificationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SendContactMethodVerificationError:
    def map(self, status_code: int, content: bytes) -> SendContactMethodVerificationErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


send_contact_method_verification_error_mapper: Final[
    ErrorMapper[SendContactMethodVerificationErrorBody]
] = _SendContactMethodVerificationError()
