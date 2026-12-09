from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_key_pair_error import CreateKeyPairErrorBody, create_key_pair_error_mapper
from ..errors.delete_key_pair_error import DeleteKeyPairErrorBody, delete_key_pair_error_mapper
from ..errors.download_default_key_pair_error import (
    DownloadDefaultKeyPairErrorBody,
    download_default_key_pair_error_mapper,
)
from ..errors.get_key_pair_error import GetKeyPairErrorBody, get_key_pair_error_mapper
from ..errors.get_key_pairs_error import GetKeyPairsErrorBody, get_key_pairs_error_mapper
from ..errors.import_key_pair_error import ImportKeyPairErrorBody, import_key_pair_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_keypairs_api import XAmzTargetAmazonLightsailKeypairsApiOrStr
from ..models.enums.x_amz_target_delete_key_pair import XAmzTargetDeleteKeyPairOrStr
from ..models.enums.x_amz_target_download_default_key_pair import XAmzTargetDownloadDefaultKeyPairOrStr
from ..models.enums.x_amz_target_get_key_pair import XAmzTargetGetKeyPairOrStr
from ..models.enums.x_amz_target_get_key_pairs import XAmzTargetGetKeyPairsOrStr
from ..models.enums.x_amz_target_import_key_pair import XAmzTargetImportKeyPairOrStr
from ..server.server import Server


class Keypairs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KeypairsWithRawResponse(client, server, auth)

    def create_key_pair(
        self,
        x_amz_target: XAmzTargetAmazonLightsailKeypairsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a custom SSH key pair that you can use with an Amazon Lightsail instance. Use the
        DownloadDefaultKeyPair action to create a Lightsail default key pair in an Amazon Web Services Region where a
        default key pair does not currently exist. The create key pair operation supports tag-based access control via
        request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_key_pair(x_amz_target, request_options=request_options))

    def delete_key_pair(
        self, x_amz_target: XAmzTargetDeleteKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified key pair by removing the public key from Amazon Lightsail. You can delete key pairs
        that were created using the ImportKeyPair and CreateKeyPair actions, as well as the Lightsail default key pair.
        A new default key pair will not be created unless you launch an instance without specifying a custom key pair,
        or you call the DownloadDefaultKeyPair API. The delete key pair operation supports tag-based access control via
        resource tags applied to the resource identified by key pair name. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_key_pair(x_amz_target, request_options=request_options))

    def download_default_key_pair(
        self,
        x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key
        pair if a default key pair does not currently exist in the Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.download_default_key_pair(x_amz_target, request_options=request_options))

    def get_key_pair(
        self, x_amz_target: XAmzTargetGetKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific key pair.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_key_pair(x_amz_target, request_options=request_options))

    def get_key_pairs(
        self, x_amz_target: XAmzTargetGetKeyPairsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all key pairs in the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_key_pairs(x_amz_target, request_options=request_options))

    def import_key_pair(
        self, x_amz_target: XAmzTargetImportKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Imports a public SSH key from a specific key pair.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_key_pair(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> KeypairsWithRawResponse:
        return self._with_raw_response


class AsyncKeypairs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKeypairsWithRawResponse(client, server, auth)

    async def create_key_pair(
        self,
        x_amz_target: XAmzTargetAmazonLightsailKeypairsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a custom SSH key pair that you can use with an Amazon Lightsail instance. Use the
        DownloadDefaultKeyPair action to create a Lightsail default key pair in an Amazon Web Services Region where a
        default key pair does not currently exist. The create key pair operation supports tag-based access control via
        request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_key_pair(x_amz_target, request_options=request_options))

    async def delete_key_pair(
        self, x_amz_target: XAmzTargetDeleteKeyPairOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified key pair by removing the public key from Amazon Lightsail. You can delete key pairs
        that were created using the ImportKeyPair and CreateKeyPair actions, as well as the Lightsail default key pair.
        A new default key pair will not be created unless you launch an instance without specifying a custom key pair,
        or you call the DownloadDefaultKeyPair API. The delete key pair operation supports tag-based access control via
        resource tags applied to the resource identified by key pair name. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_key_pair(x_amz_target, request_options=request_options))

    async def download_default_key_pair(
        self,
        x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key
        pair if a default key pair does not currently exist in the Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.download_default_key_pair(x_amz_target, request_options=request_options)
        )

    async def get_key_pair(
        self, x_amz_target: XAmzTargetGetKeyPairOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific key pair.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_key_pair(x_amz_target, request_options=request_options))

    async def get_key_pairs(
        self, x_amz_target: XAmzTargetGetKeyPairsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all key pairs in the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_key_pairs(x_amz_target, request_options=request_options))

    async def import_key_pair(
        self, x_amz_target: XAmzTargetImportKeyPairOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Imports a public SSH key from a specific key pair.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.import_key_pair(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncKeypairsWithRawResponse:
        return self._with_raw_response


class KeypairsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_key_pair(
        self,
        x_amz_target: XAmzTargetAmazonLightsailKeypairsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateKeyPairErrorBody]:
        """Creates a custom SSH key pair that you can use with an Amazon Lightsail instance. Use the
        DownloadDefaultKeyPair action to create a Lightsail default key pair in an Amazon Web Services Region where a
        default key pair does not currently exist. The create key pair operation supports tag-based access control via
        request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateKeyPair"),
            headers=[
                param[XAmzTargetAmazonLightsailKeypairsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_key_pair_error_mapper,
            request_options=request_options,
        )

    def delete_key_pair(
        self, x_amz_target: XAmzTargetDeleteKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteKeyPairErrorBody]:
        """Deletes the specified key pair by removing the public key from Amazon Lightsail. You can delete key pairs
        that were created using the ImportKeyPair and CreateKeyPair actions, as well as the Lightsail default key pair.
        A new default key pair will not be created unless you launch an instance without specifying a custom key pair,
        or you call the DownloadDefaultKeyPair API. The delete key pair operation supports tag-based access control via
        resource tags applied to the resource identified by key pair name. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteKeyPair"),
            headers=[
                param[XAmzTargetDeleteKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_key_pair_error_mapper,
            request_options=request_options,
        )

    def download_default_key_pair(
        self,
        x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DownloadDefaultKeyPairErrorBody]:
        """Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key
        pair if a default key pair does not currently exist in the Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DownloadDefaultKeyPair"),
            headers=[
                param[XAmzTargetDownloadDefaultKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=download_default_key_pair_error_mapper,
            request_options=request_options,
        )

    def get_key_pair(
        self, x_amz_target: XAmzTargetGetKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKeyPairErrorBody]:
        """Returns information about a specific key pair.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyPair"),
            headers=[
                param[XAmzTargetGetKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_key_pair_error_mapper,
            request_options=request_options,
        )

    def get_key_pairs(
        self, x_amz_target: XAmzTargetGetKeyPairsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKeyPairsErrorBody]:
        """Returns information about all key pairs in the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyPairs"),
            headers=[
                param[XAmzTargetGetKeyPairsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_key_pairs_error_mapper,
            request_options=request_options,
        )

    def import_key_pair(
        self, x_amz_target: XAmzTargetImportKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportKeyPairErrorBody]:
        """Imports a public SSH key from a specific key pair.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportKeyPair"),
            headers=[
                param[XAmzTargetImportKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=import_key_pair_error_mapper,
            request_options=request_options,
        )


class AsyncKeypairsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_key_pair(
        self,
        x_amz_target: XAmzTargetAmazonLightsailKeypairsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateKeyPairErrorBody]:
        """Creates a custom SSH key pair that you can use with an Amazon Lightsail instance. Use the
        DownloadDefaultKeyPair action to create a Lightsail default key pair in an Amazon Web Services Region where a
        default key pair does not currently exist. The create key pair operation supports tag-based access control via
        request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateKeyPair"),
            headers=[
                param[XAmzTargetAmazonLightsailKeypairsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_key_pair_error_mapper,
            request_options=request_options,
        )

    async def delete_key_pair(
        self, x_amz_target: XAmzTargetDeleteKeyPairOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteKeyPairErrorBody]:
        """Deletes the specified key pair by removing the public key from Amazon Lightsail. You can delete key pairs
        that were created using the ImportKeyPair and CreateKeyPair actions, as well as the Lightsail default key pair.
        A new default key pair will not be created unless you launch an instance without specifying a custom key pair,
        or you call the DownloadDefaultKeyPair API. The delete key pair operation supports tag-based access control via
        resource tags applied to the resource identified by key pair name. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteKeyPair"),
            headers=[
                param[XAmzTargetDeleteKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_key_pair_error_mapper,
            request_options=request_options,
        )

    async def download_default_key_pair(
        self,
        x_amz_target: XAmzTargetDownloadDefaultKeyPairOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DownloadDefaultKeyPairErrorBody]:
        """Downloads the regional Amazon Lightsail default key pair. This action also creates a Lightsail default key
        pair if a default key pair does not currently exist in the Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DownloadDefaultKeyPair"),
            headers=[
                param[XAmzTargetDownloadDefaultKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=download_default_key_pair_error_mapper,
            request_options=request_options,
        )

    async def get_key_pair(
        self, x_amz_target: XAmzTargetGetKeyPairOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKeyPairErrorBody]:
        """Returns information about a specific key pair.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyPair"),
            headers=[
                param[XAmzTargetGetKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_key_pair_error_mapper,
            request_options=request_options,
        )

    async def get_key_pairs(
        self, x_amz_target: XAmzTargetGetKeyPairsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKeyPairsErrorBody]:
        """Returns information about all key pairs in the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyPairs"),
            headers=[
                param[XAmzTargetGetKeyPairsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_key_pairs_error_mapper,
            request_options=request_options,
        )

    async def import_key_pair(
        self, x_amz_target: XAmzTargetImportKeyPairOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportKeyPairErrorBody]:
        """Imports a public SSH key from a specific key pair.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportKeyPair"),
            headers=[
                param[XAmzTargetImportKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=import_key_pair_error_mapper,
            request_options=request_options,
        )
