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
from ..errors.attach_certificate_to_distribution_error import (
    AttachCertificateToDistributionErrorBody,
    attach_certificate_to_distribution_error_mapper,
)
from ..errors.attach_load_balancer_tls_certificate_error import (
    AttachLoadBalancerTlsCertificateErrorBody,
    attach_load_balancer_tls_certificate_error_mapper,
)
from ..errors.create_certificate_error import CreateCertificateErrorBody, create_certificate_error_mapper
from ..errors.create_load_balancer_tls_certificate_error import (
    CreateLoadBalancerTlsCertificateErrorBody,
    create_load_balancer_tls_certificate_error_mapper,
)
from ..errors.delete_certificate_error import DeleteCertificateErrorBody, delete_certificate_error_mapper
from ..errors.delete_load_balancer_tls_certificate_error import (
    DeleteLoadBalancerTlsCertificateErrorBody,
    delete_load_balancer_tls_certificate_error_mapper,
)
from ..errors.detach_certificate_from_distribution_error import (
    DetachCertificateFromDistributionErrorBody,
    detach_certificate_from_distribution_error_mapper,
)
from ..errors.get_certificates_error import GetCertificatesErrorBody, get_certificates_error_mapper
from ..errors.get_load_balancer_tls_certificates_error import (
    GetLoadBalancerTlsCertificatesErrorBody,
    get_load_balancer_tls_certificates_error_mapper,
)
from ..models.enums.x_amz_target_amazon_lightsail_certificates_api import XAmzTargetAmazonLightsailCertificatesApiOrStr
from ..models.enums.x_amz_target_attach_load_balancer_tls_certificate import (
    XAmzTargetAttachLoadBalancerTlsCertificateOrStr,
)
from ..models.enums.x_amz_target_create_certificate import XAmzTargetCreateCertificateOrStr
from ..models.enums.x_amz_target_create_load_balancer_tls_certificate import (
    XAmzTargetCreateLoadBalancerTlsCertificateOrStr,
)
from ..models.enums.x_amz_target_delete_certificate import XAmzTargetDeleteCertificateOrStr
from ..models.enums.x_amz_target_delete_load_balancer_tls_certificate import (
    XAmzTargetDeleteLoadBalancerTlsCertificateOrStr,
)
from ..models.enums.x_amz_target_detach_certificate_from_distribution import (
    XAmzTargetDetachCertificateFromDistributionOrStr,
)
from ..models.enums.x_amz_target_get_certificates import XAmzTargetGetCertificatesOrStr
from ..models.enums.x_amz_target_get_load_balancer_tls_certificates import XAmzTargetGetLoadBalancerTlsCertificatesOrStr
from ..server.server import Server


class Certificates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CertificatesWithRawResponse(client, server, auth)

    def attach_certificate_to_distribution(
        self,
        x_amz_target: XAmzTargetAmazonLightsailCertificatesApiOrStr,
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
            self._with_raw_response.attach_certificate_to_distribution(x_amz_target, request_options=request_options)
        )

    def attach_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetAttachLoadBalancerTlsCertificateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a Transport Layer Security (TLS) certificate to your load balancer. TLS is just an updated, more
        secure version of Secure Socket Layer (SSL). Once you create and validate your certificate, you can attach it to
        your load balancer. You can also use this API to rotate the certificates on your account. Use the
        AttachLoadBalancerTlsCertificate action with the non-attached certificate, and it will replace the existing one
        and become the attached certificate. The AttachLoadBalancerTlsCertificate operation supports tag-based access
        control via resource tags applied to the resource identified by load balancer name. For more information, see
        the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.attach_load_balancer_tls_certificate(x_amz_target, request_options=request_options)
        )

    def create_certificate(
        self, x_amz_target: XAmzTargetCreateCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an SSL/TLS certificate for an Amazon Lightsail content delivery network (CDN) distribution and a
        container service. After the certificate is valid, use the AttachCertificateToDistribution action to use the
        certificate and its domains with your distribution. Or use the UpdateContainerService action to use the
        certificate and its domains with your container service. Only certificates created in the us-east-1 Amazon Web
        Services Region can be attached to Lightsail distributions. Lightsail distributions are global resources that
        can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all
        distributions are located in the us-east-1 Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_certificate(x_amz_target, request_options=request_options))

    def create_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetCreateLoadBalancerTlsCertificateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an SSL/TLS certificate for an Amazon Lightsail load balancer. TLS is just an updated, more secure
        version of Secure Socket Layer (SSL). The CreateLoadBalancerTlsCertificate operation supports tag-based access
        control via resource tags applied to the resource identified by load balancer name. For more information, see
        the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.create_load_balancer_tls_certificate(x_amz_target, request_options=request_options)
        )

    def delete_certificate(
        self, x_amz_target: XAmzTargetDeleteCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an SSL/TLS certificate for your Amazon Lightsail content delivery network (CDN) distribution.
        Certificates that are currently attached to a distribution cannot be deleted. Use the
        DetachCertificateFromDistribution action to detach a certificate from a distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_certificate(x_amz_target, request_options=request_options))

    def delete_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetDeleteLoadBalancerTlsCertificateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an SSL/TLS certificate associated with a Lightsail load balancer. The
        DeleteLoadBalancerTlsCertificate operation supports tag-based access control via resource tags applied to the
        resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.delete_load_balancer_tls_certificate(x_amz_target, request_options=request_options)
        )

    def detach_certificate_from_distribution(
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
            self._with_raw_response.detach_certificate_from_distribution(x_amz_target, request_options=request_options)
        )

    def get_certificates(
        self, x_amz_target: XAmzTargetGetCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about one or more Amazon Lightsail SSL/TLS certificates. To get a summary of a
        certificate, omit includeCertificateDetails from your request. The response will include only the certificate
        Amazon Resource Name (ARN), certificate name, domain name, and tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_certificates(x_amz_target, request_options=request_options))

    def get_load_balancer_tls_certificates(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerTlsCertificatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the TLS certificates that are associated with the specified Lightsail load
        balancer. TLS is just an updated, more secure version of Secure Socket Layer (SSL). You can have a maximum of 2
        certificates associated with a Lightsail load balancer. One is active and the other is inactive.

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
            self._with_raw_response.get_load_balancer_tls_certificates(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CertificatesWithRawResponse:
        return self._with_raw_response


class AsyncCertificates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCertificatesWithRawResponse(client, server, auth)

    async def attach_certificate_to_distribution(
        self,
        x_amz_target: XAmzTargetAmazonLightsailCertificatesApiOrStr,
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
            await self._with_raw_response.attach_certificate_to_distribution(
                x_amz_target, request_options=request_options
            ),
        )

    async def attach_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetAttachLoadBalancerTlsCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a Transport Layer Security (TLS) certificate to your load balancer. TLS is just an updated, more
        secure version of Secure Socket Layer (SSL). Once you create and validate your certificate, you can attach it to
        your load balancer. You can also use this API to rotate the certificates on your account. Use the
        AttachLoadBalancerTlsCertificate action with the non-attached certificate, and it will replace the existing one
        and become the attached certificate. The AttachLoadBalancerTlsCertificate operation supports tag-based access
        control via resource tags applied to the resource identified by load balancer name. For more information, see
        the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.attach_load_balancer_tls_certificate(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_certificate(
        self,
        x_amz_target: XAmzTargetCreateCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an SSL/TLS certificate for an Amazon Lightsail content delivery network (CDN) distribution and a
        container service. After the certificate is valid, use the AttachCertificateToDistribution action to use the
        certificate and its domains with your distribution. Or use the UpdateContainerService action to use the
        certificate and its domains with your container service. Only certificates created in the us-east-1 Amazon Web
        Services Region can be attached to Lightsail distributions. Lightsail distributions are global resources that
        can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all
        distributions are located in the us-east-1 Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_certificate(x_amz_target, request_options=request_options))

    async def create_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetCreateLoadBalancerTlsCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an SSL/TLS certificate for an Amazon Lightsail load balancer. TLS is just an updated, more secure
        version of Secure Socket Layer (SSL). The CreateLoadBalancerTlsCertificate operation supports tag-based access
        control via resource tags applied to the resource identified by load balancer name. For more information, see
        the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.create_load_balancer_tls_certificate(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_certificate(
        self,
        x_amz_target: XAmzTargetDeleteCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an SSL/TLS certificate for your Amazon Lightsail content delivery network (CDN) distribution.
        Certificates that are currently attached to a distribution cannot be deleted. Use the
        DetachCertificateFromDistribution action to detach a certificate from a distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_certificate(x_amz_target, request_options=request_options))

    async def delete_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetDeleteLoadBalancerTlsCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an SSL/TLS certificate associated with a Lightsail load balancer. The
        DeleteLoadBalancerTlsCertificate operation supports tag-based access control via resource tags applied to the
        resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.delete_load_balancer_tls_certificate(
                x_amz_target, request_options=request_options
            ),
        )

    async def detach_certificate_from_distribution(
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
            await self._with_raw_response.detach_certificate_from_distribution(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_certificates(
        self, x_amz_target: XAmzTargetGetCertificatesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about one or more Amazon Lightsail SSL/TLS certificates. To get a summary of a
        certificate, omit includeCertificateDetails from your request. The response will include only the certificate
        Amazon Resource Name (ARN), certificate name, domain name, and tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_certificates(x_amz_target, request_options=request_options))

    async def get_load_balancer_tls_certificates(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerTlsCertificatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the TLS certificates that are associated with the specified Lightsail load
        balancer. TLS is just an updated, more secure version of Secure Socket Layer (SSL). You can have a maximum of 2
        certificates associated with a Lightsail load balancer. One is active and the other is inactive.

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
            await self._with_raw_response.get_load_balancer_tls_certificates(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCertificatesWithRawResponse:
        return self._with_raw_response


class CertificatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_certificate_to_distribution(
        self,
        x_amz_target: XAmzTargetAmazonLightsailCertificatesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachCertificateToDistributionErrorBody]:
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
                param[XAmzTargetAmazonLightsailCertificatesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_certificate_to_distribution_error_mapper,
            request_options=request_options,
        )

    def attach_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetAttachLoadBalancerTlsCertificateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachLoadBalancerTlsCertificateErrorBody]:
        """Attaches a Transport Layer Security (TLS) certificate to your load balancer. TLS is just an updated, more
        secure version of Secure Socket Layer (SSL). Once you create and validate your certificate, you can attach it to
        your load balancer. You can also use this API to rotate the certificates on your account. Use the
        AttachLoadBalancerTlsCertificate action with the non-attached certificate, and it will replace the existing one
        and become the attached certificate. The AttachLoadBalancerTlsCertificate operation supports tag-based access
        control via resource tags applied to the resource identified by load balancer name. For more information, see
        the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachLoadBalancerTlsCertificate"),
            headers=[
                param[XAmzTargetAttachLoadBalancerTlsCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_load_balancer_tls_certificate_error_mapper,
            request_options=request_options,
        )

    def create_certificate(
        self, x_amz_target: XAmzTargetCreateCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCertificateErrorBody]:
        """Creates an SSL/TLS certificate for an Amazon Lightsail content delivery network (CDN) distribution and a
        container service. After the certificate is valid, use the AttachCertificateToDistribution action to use the
        certificate and its domains with your distribution. Or use the UpdateContainerService action to use the
        certificate and its domains with your container service. Only certificates created in the us-east-1 Amazon Web
        Services Region can be attached to Lightsail distributions. Lightsail distributions are global resources that
        can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all
        distributions are located in the us-east-1 Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCertificate"),
            headers=[
                param[XAmzTargetCreateCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_certificate_error_mapper,
            request_options=request_options,
        )

    def create_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetCreateLoadBalancerTlsCertificateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerTlsCertificateErrorBody]:
        """Creates an SSL/TLS certificate for an Amazon Lightsail load balancer. TLS is just an updated, more secure
        version of Secure Socket Layer (SSL). The CreateLoadBalancerTlsCertificate operation supports tag-based access
        control via resource tags applied to the resource identified by load balancer name. For more information, see
        the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLoadBalancerTlsCertificate"),
            headers=[
                param[XAmzTargetCreateLoadBalancerTlsCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_load_balancer_tls_certificate_error_mapper,
            request_options=request_options,
        )

    def delete_certificate(
        self, x_amz_target: XAmzTargetDeleteCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCertificateErrorBody]:
        """Deletes an SSL/TLS certificate for your Amazon Lightsail content delivery network (CDN) distribution.
        Certificates that are currently attached to a distribution cannot be deleted. Use the
        DetachCertificateFromDistribution action to detach a certificate from a distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCertificate"),
            headers=[
                param[XAmzTargetDeleteCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_certificate_error_mapper,
            request_options=request_options,
        )

    def delete_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetDeleteLoadBalancerTlsCertificateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoadBalancerTlsCertificateErrorBody]:
        """Deletes an SSL/TLS certificate associated with a Lightsail load balancer. The
        DeleteLoadBalancerTlsCertificate operation supports tag-based access control via resource tags applied to the
        resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLoadBalancerTlsCertificate"),
            headers=[
                param[XAmzTargetDeleteLoadBalancerTlsCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_load_balancer_tls_certificate_error_mapper,
            request_options=request_options,
        )

    def detach_certificate_from_distribution(
        self,
        x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachCertificateFromDistributionErrorBody]:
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
            error_mapper=detach_certificate_from_distribution_error_mapper,
            request_options=request_options,
        )

    def get_certificates(
        self, x_amz_target: XAmzTargetGetCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCertificatesErrorBody]:
        """Returns information about one or more Amazon Lightsail SSL/TLS certificates. To get a summary of a
        certificate, omit includeCertificateDetails from your request. The response will include only the certificate
        Amazon Resource Name (ARN), certificate name, domain name, and tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCertificates"),
            headers=[
                param[XAmzTargetGetCertificatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_certificates_error_mapper,
            request_options=request_options,
        )

    def get_load_balancer_tls_certificates(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerTlsCertificatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLoadBalancerTlsCertificatesErrorBody]:
        """Returns information about the TLS certificates that are associated with the specified Lightsail load
        balancer. TLS is just an updated, more secure version of Secure Socket Layer (SSL). You can have a maximum of 2
        certificates associated with a Lightsail load balancer. One is active and the other is inactive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancerTlsCertificates"),
            headers=[
                param[XAmzTargetGetLoadBalancerTlsCertificatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_load_balancer_tls_certificates_error_mapper,
            request_options=request_options,
        )


class AsyncCertificatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_certificate_to_distribution(
        self,
        x_amz_target: XAmzTargetAmazonLightsailCertificatesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachCertificateToDistributionErrorBody]:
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
                param[XAmzTargetAmazonLightsailCertificatesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_certificate_to_distribution_error_mapper,
            request_options=request_options,
        )

    async def attach_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetAttachLoadBalancerTlsCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachLoadBalancerTlsCertificateErrorBody]:
        """Attaches a Transport Layer Security (TLS) certificate to your load balancer. TLS is just an updated, more
        secure version of Secure Socket Layer (SSL). Once you create and validate your certificate, you can attach it to
        your load balancer. You can also use this API to rotate the certificates on your account. Use the
        AttachLoadBalancerTlsCertificate action with the non-attached certificate, and it will replace the existing one
        and become the attached certificate. The AttachLoadBalancerTlsCertificate operation supports tag-based access
        control via resource tags applied to the resource identified by load balancer name. For more information, see
        the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachLoadBalancerTlsCertificate"),
            headers=[
                param[XAmzTargetAttachLoadBalancerTlsCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_load_balancer_tls_certificate_error_mapper,
            request_options=request_options,
        )

    async def create_certificate(
        self,
        x_amz_target: XAmzTargetCreateCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCertificateErrorBody]:
        """Creates an SSL/TLS certificate for an Amazon Lightsail content delivery network (CDN) distribution and a
        container service. After the certificate is valid, use the AttachCertificateToDistribution action to use the
        certificate and its domains with your distribution. Or use the UpdateContainerService action to use the
        certificate and its domains with your container service. Only certificates created in the us-east-1 Amazon Web
        Services Region can be attached to Lightsail distributions. Lightsail distributions are global resources that
        can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all
        distributions are located in the us-east-1 Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCertificate"),
            headers=[
                param[XAmzTargetCreateCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_certificate_error_mapper,
            request_options=request_options,
        )

    async def create_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetCreateLoadBalancerTlsCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerTlsCertificateErrorBody]:
        """Creates an SSL/TLS certificate for an Amazon Lightsail load balancer. TLS is just an updated, more secure
        version of Secure Socket Layer (SSL). The CreateLoadBalancerTlsCertificate operation supports tag-based access
        control via resource tags applied to the resource identified by load balancer name. For more information, see
        the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLoadBalancerTlsCertificate"),
            headers=[
                param[XAmzTargetCreateLoadBalancerTlsCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_load_balancer_tls_certificate_error_mapper,
            request_options=request_options,
        )

    async def delete_certificate(
        self,
        x_amz_target: XAmzTargetDeleteCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCertificateErrorBody]:
        """Deletes an SSL/TLS certificate for your Amazon Lightsail content delivery network (CDN) distribution.
        Certificates that are currently attached to a distribution cannot be deleted. Use the
        DetachCertificateFromDistribution action to detach a certificate from a distribution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCertificate"),
            headers=[
                param[XAmzTargetDeleteCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_certificate_error_mapper,
            request_options=request_options,
        )

    async def delete_load_balancer_tls_certificate(
        self,
        x_amz_target: XAmzTargetDeleteLoadBalancerTlsCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoadBalancerTlsCertificateErrorBody]:
        """Deletes an SSL/TLS certificate associated with a Lightsail load balancer. The
        DeleteLoadBalancerTlsCertificate operation supports tag-based access control via resource tags applied to the
        resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLoadBalancerTlsCertificate"),
            headers=[
                param[XAmzTargetDeleteLoadBalancerTlsCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_load_balancer_tls_certificate_error_mapper,
            request_options=request_options,
        )

    async def detach_certificate_from_distribution(
        self,
        x_amz_target: XAmzTargetDetachCertificateFromDistributionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachCertificateFromDistributionErrorBody]:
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
            error_mapper=detach_certificate_from_distribution_error_mapper,
            request_options=request_options,
        )

    async def get_certificates(
        self, x_amz_target: XAmzTargetGetCertificatesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCertificatesErrorBody]:
        """Returns information about one or more Amazon Lightsail SSL/TLS certificates. To get a summary of a
        certificate, omit includeCertificateDetails from your request. The response will include only the certificate
        Amazon Resource Name (ARN), certificate name, domain name, and tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCertificates"),
            headers=[
                param[XAmzTargetGetCertificatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_certificates_error_mapper,
            request_options=request_options,
        )

    async def get_load_balancer_tls_certificates(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerTlsCertificatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLoadBalancerTlsCertificatesErrorBody]:
        """Returns information about the TLS certificates that are associated with the specified Lightsail load
        balancer. TLS is just an updated, more secure version of Secure Socket Layer (SSL). You can have a maximum of 2
        certificates associated with a Lightsail load balancer. One is active and the other is inactive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancerTlsCertificates"),
            headers=[
                param[XAmzTargetGetLoadBalancerTlsCertificatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_load_balancer_tls_certificates_error_mapper,
            request_options=request_options,
        )
