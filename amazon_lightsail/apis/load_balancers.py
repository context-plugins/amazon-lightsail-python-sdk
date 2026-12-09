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
from ..errors.attach_instances_to_load_balancer2_error import (
    AttachInstancesToLoadBalancer2ErrorBody,
    attach_instances_to_load_balancer2_error_mapper,
)
from ..errors.create_load_balancer_error import CreateLoadBalancerErrorBody, create_load_balancer_error_mapper
from ..errors.delete_load_balancer_error import DeleteLoadBalancerErrorBody, delete_load_balancer_error_mapper
from ..errors.detach_instances_from_load_balancer2_error import (
    DetachInstancesFromLoadBalancer2ErrorBody,
    detach_instances_from_load_balancer2_error_mapper,
)
from ..errors.get_load_balancer_error import GetLoadBalancerErrorBody, get_load_balancer_error_mapper
from ..errors.get_load_balancer_metric_data_error import (
    GetLoadBalancerMetricDataErrorBody,
    get_load_balancer_metric_data_error_mapper,
)
from ..errors.get_load_balancer_tls_policies_error import (
    GetLoadBalancerTlsPoliciesErrorBody,
    get_load_balancer_tls_policies_error_mapper,
)
from ..errors.get_load_balancers_error import GetLoadBalancersErrorBody, get_load_balancers_error_mapper
from ..errors.update_load_balancer_attribute_error import (
    UpdateLoadBalancerAttributeErrorBody,
    update_load_balancer_attribute_error_mapper,
)
from ..models.enums.x_amz_target_amazon_lightsail_load_balancers_api import (
    XAmzTargetAmazonLightsailLoadBalancersApiOrStr,
)
from ..models.enums.x_amz_target_attach_instances_to_load_balancer import XAmzTargetAttachInstancesToLoadBalancerOrStr
from ..models.enums.x_amz_target_delete_load_balancer import XAmzTargetDeleteLoadBalancerOrStr
from ..models.enums.x_amz_target_detach_instances_from_load_balancer import (
    XAmzTargetDetachInstancesFromLoadBalancerOrStr,
)
from ..models.enums.x_amz_target_get_load_balancer import XAmzTargetGetLoadBalancerOrStr
from ..models.enums.x_amz_target_get_load_balancer_metric_data import XAmzTargetGetLoadBalancerMetricDataOrStr
from ..models.enums.x_amz_target_get_load_balancer_tls_policies import XAmzTargetGetLoadBalancerTlsPoliciesOrStr
from ..models.enums.x_amz_target_get_load_balancers import XAmzTargetGetLoadBalancersOrStr
from ..models.enums.x_amz_target_update_load_balancer_attribute import XAmzTargetUpdateLoadBalancerAttributeOrStr
from ..server.server import Server


class LoadBalancers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LoadBalancersWithRawResponse(client, server, auth)

    def attach_instances_to_load_balancer2(
        self,
        x_amz_target: XAmzTargetAttachInstancesToLoadBalancerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches one or more Lightsail instances to a load balancer. After some time, the instances are attached to
        the load balancer and the health check status is available. The attach instances to load balancer operation
        supports tag-based access control via resource tags applied to the resource identified by load balancer name.
        For more information, see the Lightsail Developer Guide.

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
            self._with_raw_response.attach_instances_to_load_balancer2(x_amz_target, request_options=request_options)
        )

    def create_load_balancer(
        self,
        x_amz_target: XAmzTargetAmazonLightsailLoadBalancersApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Lightsail load balancer. To learn more about deciding whether to load balance your application, see
        Configure your Lightsail instances for load balancing. You can create up to 10 load balancers per AWS Region in
        your account. When you create a load balancer, you can specify a unique name and port settings. To change
        additional load balancer settings, use the UpdateLoadBalancerAttribute operation. The create load balancer
        operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail
        Developer Guide.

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
        return unwrap(self._with_raw_response.create_load_balancer(x_amz_target, request_options=request_options))

    def delete_load_balancer(
        self, x_amz_target: XAmzTargetDeleteLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a Lightsail load balancer and all its associated SSL/TLS certificates. Once the load balancer is
        deleted, you will need to create a new load balancer, create a new certificate, and verify domain ownership
        again. The delete load balancer operation supports tag-based access control via resource tags applied to the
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
        return unwrap(self._with_raw_response.delete_load_balancer(x_amz_target, request_options=request_options))

    def detach_instances_from_load_balancer2(
        self,
        x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches the specified instances from a Lightsail load balancer. This operation waits until the instances are
        no longer needed before they are detached from the load balancer. The detach instances from load balancer
        operation supports tag-based access control via resource tags applied to the resource identified by load
        balancer name. For more information, see the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.detach_instances_from_load_balancer2(x_amz_target, request_options=request_options)
        )

    def get_load_balancer(
        self, x_amz_target: XAmzTargetGetLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified Lightsail load balancer.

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
        return unwrap(self._with_raw_response.get_load_balancer(x_amz_target, request_options=request_options))

    def get_load_balancer_metric_data(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about health metrics for your Lightsail load balancer. Metrics report the utilization of
        your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain
        the reliability, availability, and performance of your resources.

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
            self._with_raw_response.get_load_balancer_metric_data(x_amz_target, request_options=request_options)
        )

    def get_load_balancer_tls_policies(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerTlsPoliciesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of TLS security policies that you can apply to Lightsail load balancers. For more information
        about load balancer TLS security policies, see Configuring TLS security policies on your Amazon Lightsail load
        balancers in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_load_balancer_tls_policies(x_amz_target, request_options=request_options)
        )

    def get_load_balancers(
        self, x_amz_target: XAmzTargetGetLoadBalancersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all load balancers in an account.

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
        return unwrap(self._with_raw_response.get_load_balancers(x_amz_target, request_options=request_options))

    def update_load_balancer_attribute(
        self,
        x_amz_target: XAmzTargetUpdateLoadBalancerAttributeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the specified attribute for a load balancer. You can only update one attribute at a time. The update
        load balancer attribute operation supports tag-based access control via resource tags applied to the resource
        identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.update_load_balancer_attribute(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LoadBalancersWithRawResponse:
        return self._with_raw_response


class AsyncLoadBalancers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLoadBalancersWithRawResponse(client, server, auth)

    async def attach_instances_to_load_balancer2(
        self,
        x_amz_target: XAmzTargetAttachInstancesToLoadBalancerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches one or more Lightsail instances to a load balancer. After some time, the instances are attached to
        the load balancer and the health check status is available. The attach instances to load balancer operation
        supports tag-based access control via resource tags applied to the resource identified by load balancer name.
        For more information, see the Lightsail Developer Guide.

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
            await self._with_raw_response.attach_instances_to_load_balancer2(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_load_balancer(
        self,
        x_amz_target: XAmzTargetAmazonLightsailLoadBalancersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Lightsail load balancer. To learn more about deciding whether to load balance your application, see
        Configure your Lightsail instances for load balancing. You can create up to 10 load balancers per AWS Region in
        your account. When you create a load balancer, you can specify a unique name and port settings. To change
        additional load balancer settings, use the UpdateLoadBalancerAttribute operation. The create load balancer
        operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail
        Developer Guide.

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
        return unwrap(await self._with_raw_response.create_load_balancer(x_amz_target, request_options=request_options))

    async def delete_load_balancer(
        self,
        x_amz_target: XAmzTargetDeleteLoadBalancerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a Lightsail load balancer and all its associated SSL/TLS certificates. Once the load balancer is
        deleted, you will need to create a new load balancer, create a new certificate, and verify domain ownership
        again. The delete load balancer operation supports tag-based access control via resource tags applied to the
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
        return unwrap(await self._with_raw_response.delete_load_balancer(x_amz_target, request_options=request_options))

    async def detach_instances_from_load_balancer2(
        self,
        x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches the specified instances from a Lightsail load balancer. This operation waits until the instances are
        no longer needed before they are detached from the load balancer. The detach instances from load balancer
        operation supports tag-based access control via resource tags applied to the resource identified by load
        balancer name. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.detach_instances_from_load_balancer2(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_load_balancer(
        self, x_amz_target: XAmzTargetGetLoadBalancerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified Lightsail load balancer.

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
        return unwrap(await self._with_raw_response.get_load_balancer(x_amz_target, request_options=request_options))

    async def get_load_balancer_metric_data(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about health metrics for your Lightsail load balancer. Metrics report the utilization of
        your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain
        the reliability, availability, and performance of your resources.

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
            await self._with_raw_response.get_load_balancer_metric_data(x_amz_target, request_options=request_options)
        )

    async def get_load_balancer_tls_policies(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerTlsPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of TLS security policies that you can apply to Lightsail load balancers. For more information
        about load balancer TLS security policies, see Configuring TLS security policies on your Amazon Lightsail load
        balancers in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_load_balancer_tls_policies(x_amz_target, request_options=request_options)
        )

    async def get_load_balancers(
        self, x_amz_target: XAmzTargetGetLoadBalancersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all load balancers in an account.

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
        return unwrap(await self._with_raw_response.get_load_balancers(x_amz_target, request_options=request_options))

    async def update_load_balancer_attribute(
        self,
        x_amz_target: XAmzTargetUpdateLoadBalancerAttributeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the specified attribute for a load balancer. You can only update one attribute at a time. The update
        load balancer attribute operation supports tag-based access control via resource tags applied to the resource
        identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.update_load_balancer_attribute(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLoadBalancersWithRawResponse:
        return self._with_raw_response


class LoadBalancersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_instances_to_load_balancer2(
        self,
        x_amz_target: XAmzTargetAttachInstancesToLoadBalancerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachInstancesToLoadBalancer2ErrorBody]:
        """Attaches one or more Lightsail instances to a load balancer. After some time, the instances are attached to
        the load balancer and the health check status is available. The attach instances to load balancer operation
        supports tag-based access control via resource tags applied to the resource identified by load balancer name.
        For more information, see the Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachInstancesToLoadBalancer"),
            headers=[
                param[XAmzTargetAttachInstancesToLoadBalancerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_instances_to_load_balancer2_error_mapper,
            request_options=request_options,
        )

    def create_load_balancer(
        self,
        x_amz_target: XAmzTargetAmazonLightsailLoadBalancersApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerErrorBody]:
        """Creates a Lightsail load balancer. To learn more about deciding whether to load balance your application, see
        Configure your Lightsail instances for load balancing. You can create up to 10 load balancers per AWS Region in
        your account. When you create a load balancer, you can specify a unique name and port settings. To change
        additional load balancer settings, use the UpdateLoadBalancerAttribute operation. The create load balancer
        operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLoadBalancer"),
            headers=[
                param[XAmzTargetAmazonLightsailLoadBalancersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_load_balancer_error_mapper,
            request_options=request_options,
        )

    def delete_load_balancer(
        self, x_amz_target: XAmzTargetDeleteLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLoadBalancerErrorBody]:
        """Deletes a Lightsail load balancer and all its associated SSL/TLS certificates. Once the load balancer is
        deleted, you will need to create a new load balancer, create a new certificate, and verify domain ownership
        again. The delete load balancer operation supports tag-based access control via resource tags applied to the
        resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLoadBalancer"),
            headers=[
                param[XAmzTargetDeleteLoadBalancerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_load_balancer_error_mapper,
            request_options=request_options,
        )

    def detach_instances_from_load_balancer2(
        self,
        x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachInstancesFromLoadBalancer2ErrorBody]:
        """Detaches the specified instances from a Lightsail load balancer. This operation waits until the instances are
        no longer needed before they are detached from the load balancer. The detach instances from load balancer
        operation supports tag-based access control via resource tags applied to the resource identified by load
        balancer name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachInstancesFromLoadBalancer"),
            headers=[
                param[XAmzTargetDetachInstancesFromLoadBalancerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_instances_from_load_balancer2_error_mapper,
            request_options=request_options,
        )

    def get_load_balancer(
        self, x_amz_target: XAmzTargetGetLoadBalancerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLoadBalancerErrorBody]:
        """Returns information about the specified Lightsail load balancer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancer"),
            headers=[
                param[XAmzTargetGetLoadBalancerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_load_balancer_error_mapper,
            request_options=request_options,
        )

    def get_load_balancer_metric_data(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLoadBalancerMetricDataErrorBody]:
        """Returns information about health metrics for your Lightsail load balancer. Metrics report the utilization of
        your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain
        the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancerMetricData"),
            headers=[
                param[XAmzTargetGetLoadBalancerMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_load_balancer_metric_data_error_mapper,
            request_options=request_options,
        )

    def get_load_balancer_tls_policies(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerTlsPoliciesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLoadBalancerTlsPoliciesErrorBody]:
        """Returns a list of TLS security policies that you can apply to Lightsail load balancers. For more information
        about load balancer TLS security policies, see Configuring TLS security policies on your Amazon Lightsail load
        balancers in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancerTlsPolicies"),
            headers=[
                param[XAmzTargetGetLoadBalancerTlsPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_load_balancer_tls_policies_error_mapper,
            request_options=request_options,
        )

    def get_load_balancers(
        self, x_amz_target: XAmzTargetGetLoadBalancersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLoadBalancersErrorBody]:
        """Returns information about all load balancers in an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancers"),
            headers=[
                param[XAmzTargetGetLoadBalancersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_load_balancers_error_mapper,
            request_options=request_options,
        )

    def update_load_balancer_attribute(
        self,
        x_amz_target: XAmzTargetUpdateLoadBalancerAttributeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLoadBalancerAttributeErrorBody]:
        """Updates the specified attribute for a load balancer. You can only update one attribute at a time. The update
        load balancer attribute operation supports tag-based access control via resource tags applied to the resource
        identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLoadBalancerAttribute"),
            headers=[
                param[XAmzTargetUpdateLoadBalancerAttributeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_load_balancer_attribute_error_mapper,
            request_options=request_options,
        )


class AsyncLoadBalancersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_instances_to_load_balancer2(
        self,
        x_amz_target: XAmzTargetAttachInstancesToLoadBalancerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachInstancesToLoadBalancer2ErrorBody]:
        """Attaches one or more Lightsail instances to a load balancer. After some time, the instances are attached to
        the load balancer and the health check status is available. The attach instances to load balancer operation
        supports tag-based access control via resource tags applied to the resource identified by load balancer name.
        For more information, see the Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachInstancesToLoadBalancer"),
            headers=[
                param[XAmzTargetAttachInstancesToLoadBalancerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_instances_to_load_balancer2_error_mapper,
            request_options=request_options,
        )

    async def create_load_balancer(
        self,
        x_amz_target: XAmzTargetAmazonLightsailLoadBalancersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerErrorBody]:
        """Creates a Lightsail load balancer. To learn more about deciding whether to load balance your application, see
        Configure your Lightsail instances for load balancing. You can create up to 10 load balancers per AWS Region in
        your account. When you create a load balancer, you can specify a unique name and port settings. To change
        additional load balancer settings, use the UpdateLoadBalancerAttribute operation. The create load balancer
        operation supports tag-based access control via request tags. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLoadBalancer"),
            headers=[
                param[XAmzTargetAmazonLightsailLoadBalancersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def delete_load_balancer(
        self,
        x_amz_target: XAmzTargetDeleteLoadBalancerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoadBalancerErrorBody]:
        """Deletes a Lightsail load balancer and all its associated SSL/TLS certificates. Once the load balancer is
        deleted, you will need to create a new load balancer, create a new certificate, and verify domain ownership
        again. The delete load balancer operation supports tag-based access control via resource tags applied to the
        resource identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLoadBalancer"),
            headers=[
                param[XAmzTargetDeleteLoadBalancerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def detach_instances_from_load_balancer2(
        self,
        x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachInstancesFromLoadBalancer2ErrorBody]:
        """Detaches the specified instances from a Lightsail load balancer. This operation waits until the instances are
        no longer needed before they are detached from the load balancer. The detach instances from load balancer
        operation supports tag-based access control via resource tags applied to the resource identified by load
        balancer name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachInstancesFromLoadBalancer"),
            headers=[
                param[XAmzTargetDetachInstancesFromLoadBalancerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_instances_from_load_balancer2_error_mapper,
            request_options=request_options,
        )

    async def get_load_balancer(
        self, x_amz_target: XAmzTargetGetLoadBalancerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLoadBalancerErrorBody]:
        """Returns information about the specified Lightsail load balancer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancer"),
            headers=[
                param[XAmzTargetGetLoadBalancerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def get_load_balancer_metric_data(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLoadBalancerMetricDataErrorBody]:
        """Returns information about health metrics for your Lightsail load balancer. Metrics report the utilization of
        your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain
        the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancerMetricData"),
            headers=[
                param[XAmzTargetGetLoadBalancerMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_load_balancer_metric_data_error_mapper,
            request_options=request_options,
        )

    async def get_load_balancer_tls_policies(
        self,
        x_amz_target: XAmzTargetGetLoadBalancerTlsPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLoadBalancerTlsPoliciesErrorBody]:
        """Returns a list of TLS security policies that you can apply to Lightsail load balancers. For more information
        about load balancer TLS security policies, see Configuring TLS security policies on your Amazon Lightsail load
        balancers in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancerTlsPolicies"),
            headers=[
                param[XAmzTargetGetLoadBalancerTlsPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_load_balancer_tls_policies_error_mapper,
            request_options=request_options,
        )

    async def get_load_balancers(
        self, x_amz_target: XAmzTargetGetLoadBalancersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLoadBalancersErrorBody]:
        """Returns information about all load balancers in an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoadBalancers"),
            headers=[
                param[XAmzTargetGetLoadBalancersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_load_balancers_error_mapper,
            request_options=request_options,
        )

    async def update_load_balancer_attribute(
        self,
        x_amz_target: XAmzTargetUpdateLoadBalancerAttributeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLoadBalancerAttributeErrorBody]:
        """Updates the specified attribute for a load balancer. You can only update one attribute at a time. The update
        load balancer attribute operation supports tag-based access control via resource tags applied to the resource
        identified by load balancer name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLoadBalancerAttribute"),
            headers=[
                param[XAmzTargetUpdateLoadBalancerAttributeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_load_balancer_attribute_error_mapper,
            request_options=request_options,
        )
