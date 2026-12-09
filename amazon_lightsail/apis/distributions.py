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
from ..errors.attach_certificate_to_distribution2_error import (
    AttachCertificateToDistribution2ErrorBody,
    attach_certificate_to_distribution2_error_mapper,
)
from ..errors.create_distribution_error import CreateDistributionErrorBody, create_distribution_error_mapper
from ..errors.delete_distribution_error import DeleteDistributionErrorBody, delete_distribution_error_mapper
from ..errors.detach_certificate_from_distribution2_error import (
    DetachCertificateFromDistribution2ErrorBody,
    detach_certificate_from_distribution2_error_mapper,
)
from ..errors.get_distribution_bundles_error import (
    GetDistributionBundlesErrorBody,
    get_distribution_bundles_error_mapper,
)
from ..errors.get_distribution_latest_cache_reset_error import (
    GetDistributionLatestCacheResetErrorBody,
    get_distribution_latest_cache_reset_error_mapper,
)
from ..errors.get_distribution_metric_data_error import (
    GetDistributionMetricDataErrorBody,
    get_distribution_metric_data_error_mapper,
)
from ..errors.get_distributions_error import GetDistributionsErrorBody, get_distributions_error_mapper
from ..errors.reset_distribution_cache_error import (
    ResetDistributionCacheErrorBody,
    reset_distribution_cache_error_mapper,
)
from ..errors.update_distribution_bundle_error import (
    UpdateDistributionBundleErrorBody,
    update_distribution_bundle_error_mapper,
)
from ..errors.update_distribution_error import UpdateDistributionErrorBody, update_distribution_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_distributions_api import (
    XAmzTargetAmazonLightsailDistributionsApiOrStr,
)
from ..models.enums.x_amz_target_attach_certificate_to_distribution import (
    XAmzTargetAttachCertificateToDistributionOrStr,
)
from ..models.enums.x_amz_target_delete_distribution import XAmzTargetDeleteDistributionOrStr
from ..models.enums.x_amz_target_detach_certificate_from_distribution import (
    XAmzTargetDetachCertificateFromDistributionOrStr,
)
from ..models.enums.x_amz_target_get_distribution_bundles import XAmzTargetGetDistributionBundlesOrStr
from ..models.enums.x_amz_target_get_distribution_latest_cache_reset import (
    XAmzTargetGetDistributionLatestCacheResetOrStr,
)
from ..models.enums.x_amz_target_get_distribution_metric_data import XAmzTargetGetDistributionMetricDataOrStr
from ..models.enums.x_amz_target_get_distributions import XAmzTargetGetDistributionsOrStr
from ..models.enums.x_amz_target_reset_distribution_cache import XAmzTargetResetDistributionCacheOrStr
from ..models.enums.x_amz_target_update_distribution import XAmzTargetUpdateDistributionOrStr
from ..models.enums.x_amz_target_update_distribution_bundle import XAmzTargetUpdateDistributionBundleOrStr
from ..server.server import Server


class Distributions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DistributionsWithRawResponse(client, server, auth)

    def attach_certificate_to_distribution2(
        self,
        x_amz_target: XAmzTargetAttachCertificateToDistributionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an SSL/TLS certificate to your Amazon Lightsail content delivery network (CDN) distribution. After
        the certificate is attached, your distribution accepts HTTPS traffic for all of the domains that are associated
        with the certificate. Use the CreateCertificate action to create a certificate that you can attach to your
        distribution. Only certificates created in the us-east-1 Amazon Web Services Region can be attached to Lightsail
        distributions. Lightsail distributions are global resources that can reference an origin in any Amazon Web
        Services Region, and distribute its content globally. However, all distributions are located in the us-east-1
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.attach_certificate_to_distribution2(x_amz_target, request_options=request_options)
        )

    def create_distribution(
        self,
        x_amz_target: XAmzTargetAmazonLightsailDistributionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Lightsail content delivery network (CDN) distribution. A distribution is a globally
        distributed network of caching servers that improve the performance of your website or web application hosted on
        a Lightsail instance. For more information, see Content delivery networks in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_distribution(x_amz_target, request_options=request_options))

    def delete_distribution(
        self, x_amz_target: XAmzTargetDeleteDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes your Amazon Lightsail content delivery network (CDN) distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_distribution(x_amz_target, request_options=request_options))

    def detach_certificate_from_distribution2(
        self,
        x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches an SSL/TLS certificate from your Amazon Lightsail content delivery network (CDN) distribution. After
        the certificate is detached, your distribution stops accepting traffic for all of the domains that are
        associated with the certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.detach_certificate_from_distribution2(x_amz_target, request_options=request_options)
        )

    def get_distribution_bundles(
        self,
        x_amz_target: XAmzTargetGetDistributionBundlesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the bundles that can be applied to your Amazon Lightsail content delivery network (CDN)
        distributions. A distribution bundle specifies the monthly network transfer quota and monthly cost of your
        distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_distribution_bundles(x_amz_target, request_options=request_options))

    def get_distribution_latest_cache_reset(
        self,
        x_amz_target: XAmzTargetGetDistributionLatestCacheResetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the timestamp and status of the last cache reset of a specific Amazon Lightsail content delivery
        network (CDN) distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_distribution_latest_cache_reset(x_amz_target, request_options=request_options)
        )

    def get_distribution_metric_data(
        self,
        x_amz_target: XAmzTargetGetDistributionMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data points of a specific metric for an Amazon Lightsail content delivery network (CDN)
        distribution. Metrics report the utilization of your resources, and the error counts generated by them. Monitor
        and collect metric data regularly to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_distribution_metric_data(x_amz_target, request_options=request_options)
        )

    def get_distributions(
        self, x_amz_target: XAmzTargetGetDistributionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about one or more of your Amazon Lightsail content delivery network (CDN) distributions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_distributions(x_amz_target, request_options=request_options))

    def reset_distribution_cache(
        self,
        x_amz_target: XAmzTargetResetDistributionCacheOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes currently cached content from your Amazon Lightsail content delivery network (CDN) distribution.
        After resetting the cache, the next time a content request is made, your distribution pulls, serves, and caches
        it from the origin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_distribution_cache(x_amz_target, request_options=request_options))

    def update_distribution(
        self, x_amz_target: XAmzTargetUpdateDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing Amazon Lightsail content delivery network (CDN) distribution. Use this action to update
        the configuration of your existing distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_distribution(x_amz_target, request_options=request_options))

    def update_distribution_bundle(
        self,
        x_amz_target: XAmzTargetUpdateDistributionBundleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the bundle of your Amazon Lightsail content delivery network (CDN) distribution. A distribution
        bundle specifies the monthly network transfer quota and monthly cost of your distribution. Update your
        distribution's bundle if your distribution is going over its monthly network transfer quota and is incurring an
        overage fee. You can update your distribution's bundle only one time within your monthly Amazon Web Services
        billing cycle. To determine if you can update your distribution's bundle, use the GetDistributions action. The
        ableToUpdateBundle parameter in the result will indicate whether you can currently update your distribution's
        bundle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_distribution_bundle(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DistributionsWithRawResponse:
        return self._with_raw_response


class AsyncDistributions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDistributionsWithRawResponse(client, server, auth)

    async def attach_certificate_to_distribution2(
        self,
        x_amz_target: XAmzTargetAttachCertificateToDistributionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an SSL/TLS certificate to your Amazon Lightsail content delivery network (CDN) distribution. After
        the certificate is attached, your distribution accepts HTTPS traffic for all of the domains that are associated
        with the certificate. Use the CreateCertificate action to create a certificate that you can attach to your
        distribution. Only certificates created in the us-east-1 Amazon Web Services Region can be attached to Lightsail
        distributions. Lightsail distributions are global resources that can reference an origin in any Amazon Web
        Services Region, and distribute its content globally. However, all distributions are located in the us-east-1
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.attach_certificate_to_distribution2(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_distribution(
        self,
        x_amz_target: XAmzTargetAmazonLightsailDistributionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Lightsail content delivery network (CDN) distribution. A distribution is a globally
        distributed network of caching servers that improve the performance of your website or web application hosted on
        a Lightsail instance. For more information, see Content delivery networks in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_distribution(x_amz_target, request_options=request_options))

    async def delete_distribution(
        self,
        x_amz_target: XAmzTargetDeleteDistributionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes your Amazon Lightsail content delivery network (CDN) distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_distribution(x_amz_target, request_options=request_options))

    async def detach_certificate_from_distribution2(
        self,
        x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches an SSL/TLS certificate from your Amazon Lightsail content delivery network (CDN) distribution. After
        the certificate is detached, your distribution stops accepting traffic for all of the domains that are
        associated with the certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.detach_certificate_from_distribution2(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_distribution_bundles(
        self,
        x_amz_target: XAmzTargetGetDistributionBundlesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the bundles that can be applied to your Amazon Lightsail content delivery network (CDN)
        distributions. A distribution bundle specifies the monthly network transfer quota and monthly cost of your
        distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_distribution_bundles(x_amz_target, request_options=request_options)
        )

    async def get_distribution_latest_cache_reset(
        self,
        x_amz_target: XAmzTargetGetDistributionLatestCacheResetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the timestamp and status of the last cache reset of a specific Amazon Lightsail content delivery
        network (CDN) distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_distribution_latest_cache_reset(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_distribution_metric_data(
        self,
        x_amz_target: XAmzTargetGetDistributionMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data points of a specific metric for an Amazon Lightsail content delivery network (CDN)
        distribution. Metrics report the utilization of your resources, and the error counts generated by them. Monitor
        and collect metric data regularly to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_distribution_metric_data(x_amz_target, request_options=request_options)
        )

    async def get_distributions(
        self, x_amz_target: XAmzTargetGetDistributionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about one or more of your Amazon Lightsail content delivery network (CDN) distributions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_distributions(x_amz_target, request_options=request_options))

    async def reset_distribution_cache(
        self,
        x_amz_target: XAmzTargetResetDistributionCacheOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes currently cached content from your Amazon Lightsail content delivery network (CDN) distribution.
        After resetting the cache, the next time a content request is made, your distribution pulls, serves, and caches
        it from the origin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reset_distribution_cache(x_amz_target, request_options=request_options)
        )

    async def update_distribution(
        self,
        x_amz_target: XAmzTargetUpdateDistributionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing Amazon Lightsail content delivery network (CDN) distribution. Use this action to update
        the configuration of your existing distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_distribution(x_amz_target, request_options=request_options))

    async def update_distribution_bundle(
        self,
        x_amz_target: XAmzTargetUpdateDistributionBundleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the bundle of your Amazon Lightsail content delivery network (CDN) distribution. A distribution
        bundle specifies the monthly network transfer quota and monthly cost of your distribution. Update your
        distribution's bundle if your distribution is going over its monthly network transfer quota and is incurring an
        overage fee. You can update your distribution's bundle only one time within your monthly Amazon Web Services
        billing cycle. To determine if you can update your distribution's bundle, use the GetDistributions action. The
        ableToUpdateBundle parameter in the result will indicate whether you can currently update your distribution's
        bundle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_distribution_bundle(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDistributionsWithRawResponse:
        return self._with_raw_response


class DistributionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_certificate_to_distribution2(
        self,
        x_amz_target: XAmzTargetAttachCertificateToDistributionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachCertificateToDistribution2ErrorBody]:
        """Attaches an SSL/TLS certificate to your Amazon Lightsail content delivery network (CDN) distribution. After
        the certificate is attached, your distribution accepts HTTPS traffic for all of the domains that are associated
        with the certificate. Use the CreateCertificate action to create a certificate that you can attach to your
        distribution. Only certificates created in the us-east-1 Amazon Web Services Region can be attached to Lightsail
        distributions. Lightsail distributions are global resources that can reference an origin in any Amazon Web
        Services Region, and distribute its content globally. However, all distributions are located in the us-east-1
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachCertificateToDistribution"),
            headers=[
                param[XAmzTargetAttachCertificateToDistributionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_certificate_to_distribution2_error_mapper,
            request_options=request_options,
        )

    def create_distribution(
        self,
        x_amz_target: XAmzTargetAmazonLightsailDistributionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDistributionErrorBody]:
        """Creates an Amazon Lightsail content delivery network (CDN) distribution. A distribution is a globally
        distributed network of caching servers that improve the performance of your website or web application hosted on
        a Lightsail instance. For more information, see Content delivery networks in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDistribution"),
            headers=[
                param[XAmzTargetAmazonLightsailDistributionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_distribution_error_mapper,
            request_options=request_options,
        )

    def delete_distribution(
        self, x_amz_target: XAmzTargetDeleteDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDistributionErrorBody]:
        """Deletes your Amazon Lightsail content delivery network (CDN) distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDistribution"),
            headers=[
                param[XAmzTargetDeleteDistributionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_distribution_error_mapper,
            request_options=request_options,
        )

    def detach_certificate_from_distribution2(
        self,
        x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachCertificateFromDistribution2ErrorBody]:
        """Detaches an SSL/TLS certificate from your Amazon Lightsail content delivery network (CDN) distribution. After
        the certificate is detached, your distribution stops accepting traffic for all of the domains that are
        associated with the certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachCertificateFromDistribution"),
            headers=[
                param[XAmzTargetDetachCertificateFromDistributionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_certificate_from_distribution2_error_mapper,
            request_options=request_options,
        )

    def get_distribution_bundles(
        self,
        x_amz_target: XAmzTargetGetDistributionBundlesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDistributionBundlesErrorBody]:
        """Returns the bundles that can be applied to your Amazon Lightsail content delivery network (CDN)
        distributions. A distribution bundle specifies the monthly network transfer quota and monthly cost of your
        distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDistributionBundles"),
            headers=[
                param[XAmzTargetGetDistributionBundlesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_distribution_bundles_error_mapper,
            request_options=request_options,
        )

    def get_distribution_latest_cache_reset(
        self,
        x_amz_target: XAmzTargetGetDistributionLatestCacheResetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDistributionLatestCacheResetErrorBody]:
        """Returns the timestamp and status of the last cache reset of a specific Amazon Lightsail content delivery
        network (CDN) distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDistributionLatestCacheReset"),
            headers=[
                param[XAmzTargetGetDistributionLatestCacheResetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_distribution_latest_cache_reset_error_mapper,
            request_options=request_options,
        )

    def get_distribution_metric_data(
        self,
        x_amz_target: XAmzTargetGetDistributionMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDistributionMetricDataErrorBody]:
        """Returns the data points of a specific metric for an Amazon Lightsail content delivery network (CDN)
        distribution. Metrics report the utilization of your resources, and the error counts generated by them. Monitor
        and collect metric data regularly to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDistributionMetricData"),
            headers=[
                param[XAmzTargetGetDistributionMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_distribution_metric_data_error_mapper,
            request_options=request_options,
        )

    def get_distributions(
        self, x_amz_target: XAmzTargetGetDistributionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDistributionsErrorBody]:
        """Returns information about one or more of your Amazon Lightsail content delivery network (CDN) distributions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDistributions"),
            headers=[
                param[XAmzTargetGetDistributionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_distributions_error_mapper,
            request_options=request_options,
        )

    def reset_distribution_cache(
        self,
        x_amz_target: XAmzTargetResetDistributionCacheOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResetDistributionCacheErrorBody]:
        """Deletes currently cached content from your Amazon Lightsail content delivery network (CDN) distribution.
        After resetting the cache, the next time a content request is made, your distribution pulls, serves, and caches
        it from the origin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ResetDistributionCache"),
            headers=[
                param[XAmzTargetResetDistributionCacheOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reset_distribution_cache_error_mapper,
            request_options=request_options,
        )

    def update_distribution(
        self, x_amz_target: XAmzTargetUpdateDistributionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDistributionErrorBody]:
        """Updates an existing Amazon Lightsail content delivery network (CDN) distribution. Use this action to update
        the configuration of your existing distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDistribution"),
            headers=[
                param[XAmzTargetUpdateDistributionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_distribution_error_mapper,
            request_options=request_options,
        )

    def update_distribution_bundle(
        self,
        x_amz_target: XAmzTargetUpdateDistributionBundleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDistributionBundleErrorBody]:
        """Updates the bundle of your Amazon Lightsail content delivery network (CDN) distribution. A distribution
        bundle specifies the monthly network transfer quota and monthly cost of your distribution. Update your
        distribution's bundle if your distribution is going over its monthly network transfer quota and is incurring an
        overage fee. You can update your distribution's bundle only one time within your monthly Amazon Web Services
        billing cycle. To determine if you can update your distribution's bundle, use the GetDistributions action. The
        ableToUpdateBundle parameter in the result will indicate whether you can currently update your distribution's
        bundle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDistributionBundle"),
            headers=[
                param[XAmzTargetUpdateDistributionBundleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_distribution_bundle_error_mapper,
            request_options=request_options,
        )


class AsyncDistributionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_certificate_to_distribution2(
        self,
        x_amz_target: XAmzTargetAttachCertificateToDistributionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachCertificateToDistribution2ErrorBody]:
        """Attaches an SSL/TLS certificate to your Amazon Lightsail content delivery network (CDN) distribution. After
        the certificate is attached, your distribution accepts HTTPS traffic for all of the domains that are associated
        with the certificate. Use the CreateCertificate action to create a certificate that you can attach to your
        distribution. Only certificates created in the us-east-1 Amazon Web Services Region can be attached to Lightsail
        distributions. Lightsail distributions are global resources that can reference an origin in any Amazon Web
        Services Region, and distribute its content globally. However, all distributions are located in the us-east-1
        Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachCertificateToDistribution"),
            headers=[
                param[XAmzTargetAttachCertificateToDistributionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_certificate_to_distribution2_error_mapper,
            request_options=request_options,
        )

    async def create_distribution(
        self,
        x_amz_target: XAmzTargetAmazonLightsailDistributionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDistributionErrorBody]:
        """Creates an Amazon Lightsail content delivery network (CDN) distribution. A distribution is a globally
        distributed network of caching servers that improve the performance of your website or web application hosted on
        a Lightsail instance. For more information, see Content delivery networks in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDistribution"),
            headers=[
                param[XAmzTargetAmazonLightsailDistributionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_distribution_error_mapper,
            request_options=request_options,
        )

    async def delete_distribution(
        self,
        x_amz_target: XAmzTargetDeleteDistributionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDistributionErrorBody]:
        """Deletes your Amazon Lightsail content delivery network (CDN) distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDistribution"),
            headers=[
                param[XAmzTargetDeleteDistributionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_distribution_error_mapper,
            request_options=request_options,
        )

    async def detach_certificate_from_distribution2(
        self,
        x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachCertificateFromDistribution2ErrorBody]:
        """Detaches an SSL/TLS certificate from your Amazon Lightsail content delivery network (CDN) distribution. After
        the certificate is detached, your distribution stops accepting traffic for all of the domains that are
        associated with the certificate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachCertificateFromDistribution"),
            headers=[
                param[XAmzTargetDetachCertificateFromDistributionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_certificate_from_distribution2_error_mapper,
            request_options=request_options,
        )

    async def get_distribution_bundles(
        self,
        x_amz_target: XAmzTargetGetDistributionBundlesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDistributionBundlesErrorBody]:
        """Returns the bundles that can be applied to your Amazon Lightsail content delivery network (CDN)
        distributions. A distribution bundle specifies the monthly network transfer quota and monthly cost of your
        distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDistributionBundles"),
            headers=[
                param[XAmzTargetGetDistributionBundlesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_distribution_bundles_error_mapper,
            request_options=request_options,
        )

    async def get_distribution_latest_cache_reset(
        self,
        x_amz_target: XAmzTargetGetDistributionLatestCacheResetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDistributionLatestCacheResetErrorBody]:
        """Returns the timestamp and status of the last cache reset of a specific Amazon Lightsail content delivery
        network (CDN) distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDistributionLatestCacheReset"),
            headers=[
                param[XAmzTargetGetDistributionLatestCacheResetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_distribution_latest_cache_reset_error_mapper,
            request_options=request_options,
        )

    async def get_distribution_metric_data(
        self,
        x_amz_target: XAmzTargetGetDistributionMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDistributionMetricDataErrorBody]:
        """Returns the data points of a specific metric for an Amazon Lightsail content delivery network (CDN)
        distribution. Metrics report the utilization of your resources, and the error counts generated by them. Monitor
        and collect metric data regularly to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDistributionMetricData"),
            headers=[
                param[XAmzTargetGetDistributionMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_distribution_metric_data_error_mapper,
            request_options=request_options,
        )

    async def get_distributions(
        self, x_amz_target: XAmzTargetGetDistributionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDistributionsErrorBody]:
        """Returns information about one or more of your Amazon Lightsail content delivery network (CDN) distributions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDistributions"),
            headers=[
                param[XAmzTargetGetDistributionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_distributions_error_mapper,
            request_options=request_options,
        )

    async def reset_distribution_cache(
        self,
        x_amz_target: XAmzTargetResetDistributionCacheOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResetDistributionCacheErrorBody]:
        """Deletes currently cached content from your Amazon Lightsail content delivery network (CDN) distribution.
        After resetting the cache, the next time a content request is made, your distribution pulls, serves, and caches
        it from the origin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ResetDistributionCache"),
            headers=[
                param[XAmzTargetResetDistributionCacheOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reset_distribution_cache_error_mapper,
            request_options=request_options,
        )

    async def update_distribution(
        self,
        x_amz_target: XAmzTargetUpdateDistributionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDistributionErrorBody]:
        """Updates an existing Amazon Lightsail content delivery network (CDN) distribution. Use this action to update
        the configuration of your existing distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDistribution"),
            headers=[
                param[XAmzTargetUpdateDistributionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_distribution_error_mapper,
            request_options=request_options,
        )

    async def update_distribution_bundle(
        self,
        x_amz_target: XAmzTargetUpdateDistributionBundleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDistributionBundleErrorBody]:
        """Updates the bundle of your Amazon Lightsail content delivery network (CDN) distribution. A distribution
        bundle specifies the monthly network transfer quota and monthly cost of your distribution. Update your
        distribution's bundle if your distribution is going over its monthly network transfer quota and is incurring an
        overage fee. You can update your distribution's bundle only one time within your monthly Amazon Web Services
        billing cycle. To determine if you can update your distribution's bundle, use the GetDistributions action. The
        ableToUpdateBundle parameter in the result will indicate whether you can currently update your distribution's
        bundle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDistributionBundle"),
            headers=[
                param[XAmzTargetUpdateDistributionBundleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_distribution_bundle_error_mapper,
            request_options=request_options,
        )
