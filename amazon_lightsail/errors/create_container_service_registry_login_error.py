from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateContainerServiceRegistryLoginErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateContainerServiceRegistryLoginError:
    def map(self, status_code: int, content: bytes) -> CreateContainerServiceRegistryLoginErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 428 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_container_service_registry_login_error_mapper: Final[
    ErrorMapper[CreateContainerServiceRegistryLoginErrorBody]
] = _CreateContainerServiceRegistryLoginError()
