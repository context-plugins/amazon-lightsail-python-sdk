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
from ..errors.attach_instances_to_load_balancer_error import (
    AttachInstancesToLoadBalancerErrorBody,
    attach_instances_to_load_balancer_error_mapper,
)
from ..errors.close_instance_public_ports_error import (
    CloseInstancePublicPortsErrorBody,
    close_instance_public_ports_error_mapper,
)
from ..errors.create_instances_error import CreateInstancesErrorBody, create_instances_error_mapper
from ..errors.create_instances_from_snapshot_error import (
    CreateInstancesFromSnapshotErrorBody,
    create_instances_from_snapshot_error_mapper,
)
from ..errors.delete_instance_error import DeleteInstanceErrorBody, delete_instance_error_mapper
from ..errors.detach_instances_from_load_balancer_error import (
    DetachInstancesFromLoadBalancerErrorBody,
    detach_instances_from_load_balancer_error_mapper,
)
from ..errors.get_instance_access_details_error import (
    GetInstanceAccessDetailsErrorBody,
    get_instance_access_details_error_mapper,
)
from ..errors.get_instance_error import GetInstanceErrorBody, get_instance_error_mapper
from ..errors.get_instance_metric_data_error import (
    GetInstanceMetricDataErrorBody,
    get_instance_metric_data_error_mapper,
)
from ..errors.get_instance_port_states_error import (
    GetInstancePortStatesErrorBody,
    get_instance_port_states_error_mapper,
)
from ..errors.get_instance_state_error import GetInstanceStateErrorBody, get_instance_state_error_mapper
from ..errors.get_instances_error import GetInstancesErrorBody, get_instances_error_mapper
from ..errors.open_instance_public_ports_error import (
    OpenInstancePublicPortsErrorBody,
    open_instance_public_ports_error_mapper,
)
from ..errors.put_instance_public_ports_error import (
    PutInstancePublicPortsErrorBody,
    put_instance_public_ports_error_mapper,
)
from ..errors.reboot_instance_error import RebootInstanceErrorBody, reboot_instance_error_mapper
from ..errors.setup_instance_https_error import SetupInstanceHttpsErrorBody, setup_instance_https_error_mapper
from ..errors.start_instance_error import StartInstanceErrorBody, start_instance_error_mapper
from ..errors.stop_instance_error import StopInstanceErrorBody, stop_instance_error_mapper
from ..errors.update_instance_metadata_options_error import (
    UpdateInstanceMetadataOptionsErrorBody,
    update_instance_metadata_options_error_mapper,
)
from ..models.enums.x_amz_target_amazon_lightsail_instances_api import XAmzTargetAmazonLightsailInstancesApiOrStr
from ..models.enums.x_amz_target_close_instance_public_ports import XAmzTargetCloseInstancePublicPortsOrStr
from ..models.enums.x_amz_target_create_instances import XAmzTargetCreateInstancesOrStr
from ..models.enums.x_amz_target_create_instances_from_snapshot import XAmzTargetCreateInstancesFromSnapshotOrStr
from ..models.enums.x_amz_target_delete_instance import XAmzTargetDeleteInstanceOrStr
from ..models.enums.x_amz_target_detach_instances_from_load_balancer import (
    XAmzTargetDetachInstancesFromLoadBalancerOrStr,
)
from ..models.enums.x_amz_target_get_instance import XAmzTargetGetInstanceOrStr
from ..models.enums.x_amz_target_get_instance_access_details import XAmzTargetGetInstanceAccessDetailsOrStr
from ..models.enums.x_amz_target_get_instance_metric_data import XAmzTargetGetInstanceMetricDataOrStr
from ..models.enums.x_amz_target_get_instance_port_states import XAmzTargetGetInstancePortStatesOrStr
from ..models.enums.x_amz_target_get_instance_state import XAmzTargetGetInstanceStateOrStr
from ..models.enums.x_amz_target_get_instances import XAmzTargetGetInstancesOrStr
from ..models.enums.x_amz_target_open_instance_public_ports import XAmzTargetOpenInstancePublicPortsOrStr
from ..models.enums.x_amz_target_put_instance_public_ports import XAmzTargetPutInstancePublicPortsOrStr
from ..models.enums.x_amz_target_reboot_instance import XAmzTargetRebootInstanceOrStr
from ..models.enums.x_amz_target_setup_instance_https import XAmzTargetSetupInstanceHttpsOrStr
from ..models.enums.x_amz_target_start_instance import XAmzTargetStartInstanceOrStr
from ..models.enums.x_amz_target_stop_instance import XAmzTargetStopInstanceOrStr
from ..models.enums.x_amz_target_update_instance_metadata_options import XAmzTargetUpdateInstanceMetadataOptionsOrStr
from ..server.server import Server


class Instances:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstancesWithRawResponse(client, server, auth)

    def attach_instances_to_load_balancer(
        self,
        x_amz_target: XAmzTargetAmazonLightsailInstancesApiOrStr,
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
            self._with_raw_response.attach_instances_to_load_balancer(x_amz_target, request_options=request_options)
        )

    def close_instance_public_ports(
        self,
        x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based
        access control via resource tags applied to the resource identified by instanceName. For more information, see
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
            self._with_raw_response.close_instance_public_ports(x_amz_target, request_options=request_options)
        )

    def create_instances(
        self, x_amz_target: XAmzTargetCreateInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates one or more Amazon Lightsail instances. The create instances operation supports tag-based access
        control via request tags. For more information, see the Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.create_instances(x_amz_target, request_options=request_options))

    def create_instances_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances
        from snapshot operation supports tag-based access control via request tags and resource tags applied to the
        resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.create_instances_from_snapshot(x_amz_target, request_options=request_options)
        )

    def delete_instance(
        self, x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Amazon Lightsail instance. The delete instance operation supports tag-based access control via
        resource tags applied to the resource identified by instance name. For more information, see the Amazon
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
        return unwrap(self._with_raw_response.delete_instance(x_amz_target, request_options=request_options))

    def detach_instances_from_load_balancer(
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
            self._with_raw_response.detach_instances_from_load_balancer(x_amz_target, request_options=request_options)
        )

    def get_instance(
        self, x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific Amazon Lightsail instance, which is a virtual private server.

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
        return unwrap(self._with_raw_response.get_instance(x_amz_target, request_options=request_options))

    def get_instance_access_details(
        self,
        x_amz_target: XAmzTargetGetInstanceAccessDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns temporary SSH keys you can use to connect to a specific virtual private server, or instance. The get
        instance access details operation supports tag-based access control via resource tags applied to the resource
        identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.get_instance_access_details(x_amz_target, request_options=request_options)
        )

    def get_instance_metric_data(
        self, x_amz_target: XAmzTargetGetInstanceMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the data points for the specified Amazon Lightsail instance metric, given an instance name. Metrics
        report the utilization of your resources, and the error counts generated by them. Monitor and collect metric
        data regularly to maintain the reliability, availability, and performance of your resources.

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
        return unwrap(self._with_raw_response.get_instance_metric_data(x_amz_target, request_options=request_options))

    def get_instance_port_states(
        self, x_amz_target: XAmzTargetGetInstancePortStatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the firewall port states for a specific Amazon Lightsail instance, the IP addresses allowed to
        connect to the instance through the ports, and the protocol.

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
        return unwrap(self._with_raw_response.get_instance_port_states(x_amz_target, request_options=request_options))

    def get_instance_state(
        self, x_amz_target: XAmzTargetGetInstanceStateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the state of a specific instance. Works on one instance at a time.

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
        return unwrap(self._with_raw_response.get_instance_state(x_amz_target, request_options=request_options))

    def get_instances(
        self, x_amz_target: XAmzTargetGetInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all Amazon Lightsail virtual private servers, or instances.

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
        return unwrap(self._with_raw_response.get_instances(x_amz_target, request_options=request_options))

    def open_instance_public_ports(
        self,
        x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access
        control via resource tags applied to the resource identified by instanceName. For more information, see the
        Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.open_instance_public_ports(x_amz_target, request_options=request_options))

    def put_instance_public_ports(
        self,
        x_amz_target: XAmzTargetPutInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. This action also closes all currently open ports that are not
        included in the request. Include all of the ports and the protocols you want to open in your
        PutInstancePublicPortsrequest. Or use the OpenInstancePublicPorts action to open ports without closing currently
        open ports. The PutInstancePublicPorts action supports tag-based access control via resource tags applied to the
        resource identified by instanceName. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.put_instance_public_ports(x_amz_target, request_options=request_options))

    def reboot_instance(
        self, x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Restarts a specific instance. The reboot instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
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
        return unwrap(self._with_raw_response.reboot_instance(x_amz_target, request_options=request_options))

    def setup_instance_https(
        self, x_amz_target: XAmzTargetSetupInstanceHttpsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an SSL/TLS certificate that secures traffic for your website. After the certificate is created, it is
        installed on the specified Lightsail instance. If you provide more than one domain name in the request, at least
        one name must be less than or equal to 63 characters in length.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.setup_instance_https(x_amz_target, request_options=request_options))

    def start_instance(
        self, x_amz_target: XAmzTargetStartInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts a specific Amazon Lightsail instance from a stopped state. To restart an instance, use the reboot
        instance operation. When you start a stopped instance, Lightsail assigns a new public IP address to the
        instance. To use the same IP address after stopping and starting an instance, create a static IP address and
        attach it to the instance. For more information, see the Amazon Lightsail Developer Guide. The start instance
        operation supports tag-based access control via resource tags applied to the resource identified by instance
        name. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.start_instance(x_amz_target, request_options=request_options))

    def stop_instance(
        self, x_amz_target: XAmzTargetStopInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops a specific Amazon Lightsail instance that is currently running. When you start a stopped instance,
        Lightsail assigns a new public IP address to the instance. To use the same IP address after stopping and
        starting an instance, create a static IP address and attach it to the instance. For more information, see the
        Amazon Lightsail Developer Guide. The stop instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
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
        return unwrap(self._with_raw_response.stop_instance(x_amz_target, request_options=request_options))

    def update_instance_metadata_options(
        self,
        x_amz_target: XAmzTargetUpdateInstanceMetadataOptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the Amazon Lightsail instance metadata parameters on a running or stopped instance. When you modify
        the parameters on a running instance, the GetInstance or GetInstances API operation initially responds with a
        state of pending. After the parameter modifications are successfully applied, the state changes to applied in
        subsequent GetInstance or GetInstances API calls. For more information, see Use IMDSv2 with an Amazon Lightsail
        instance in the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.update_instance_metadata_options(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> InstancesWithRawResponse:
        return self._with_raw_response


class AsyncInstances:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstancesWithRawResponse(client, server, auth)

    async def attach_instances_to_load_balancer(
        self,
        x_amz_target: XAmzTargetAmazonLightsailInstancesApiOrStr,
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
            await self._with_raw_response.attach_instances_to_load_balancer(
                x_amz_target, request_options=request_options
            ),
        )

    async def close_instance_public_ports(
        self,
        x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based
        access control via resource tags applied to the resource identified by instanceName. For more information, see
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
            await self._with_raw_response.close_instance_public_ports(x_amz_target, request_options=request_options)
        )

    async def create_instances(
        self, x_amz_target: XAmzTargetCreateInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates one or more Amazon Lightsail instances. The create instances operation supports tag-based access
        control via request tags. For more information, see the Lightsail Developer Guide.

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
        return unwrap(await self._with_raw_response.create_instances(x_amz_target, request_options=request_options))

    async def create_instances_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances
        from snapshot operation supports tag-based access control via request tags and resource tags applied to the
        resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.create_instances_from_snapshot(x_amz_target, request_options=request_options)
        )

    async def delete_instance(
        self, x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Amazon Lightsail instance. The delete instance operation supports tag-based access control via
        resource tags applied to the resource identified by instance name. For more information, see the Amazon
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
        return unwrap(await self._with_raw_response.delete_instance(x_amz_target, request_options=request_options))

    async def detach_instances_from_load_balancer(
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
            await self._with_raw_response.detach_instances_from_load_balancer(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_instance(
        self, x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific Amazon Lightsail instance, which is a virtual private server.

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
        return unwrap(await self._with_raw_response.get_instance(x_amz_target, request_options=request_options))

    async def get_instance_access_details(
        self,
        x_amz_target: XAmzTargetGetInstanceAccessDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns temporary SSH keys you can use to connect to a specific virtual private server, or instance. The get
        instance access details operation supports tag-based access control via resource tags applied to the resource
        identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.get_instance_access_details(x_amz_target, request_options=request_options)
        )

    async def get_instance_metric_data(
        self,
        x_amz_target: XAmzTargetGetInstanceMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data points for the specified Amazon Lightsail instance metric, given an instance name. Metrics
        report the utilization of your resources, and the error counts generated by them. Monitor and collect metric
        data regularly to maintain the reliability, availability, and performance of your resources.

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
            await self._with_raw_response.get_instance_metric_data(x_amz_target, request_options=request_options)
        )

    async def get_instance_port_states(
        self,
        x_amz_target: XAmzTargetGetInstancePortStatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the firewall port states for a specific Amazon Lightsail instance, the IP addresses allowed to
        connect to the instance through the ports, and the protocol.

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
            await self._with_raw_response.get_instance_port_states(x_amz_target, request_options=request_options)
        )

    async def get_instance_state(
        self, x_amz_target: XAmzTargetGetInstanceStateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the state of a specific instance. Works on one instance at a time.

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
        return unwrap(await self._with_raw_response.get_instance_state(x_amz_target, request_options=request_options))

    async def get_instances(
        self, x_amz_target: XAmzTargetGetInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all Amazon Lightsail virtual private servers, or instances.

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
        return unwrap(await self._with_raw_response.get_instances(x_amz_target, request_options=request_options))

    async def open_instance_public_ports(
        self,
        x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access
        control via resource tags applied to the resource identified by instanceName. For more information, see the
        Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.open_instance_public_ports(x_amz_target, request_options=request_options)
        )

    async def put_instance_public_ports(
        self,
        x_amz_target: XAmzTargetPutInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. This action also closes all currently open ports that are not
        included in the request. Include all of the ports and the protocols you want to open in your
        PutInstancePublicPortsrequest. Or use the OpenInstancePublicPorts action to open ports without closing currently
        open ports. The PutInstancePublicPorts action supports tag-based access control via resource tags applied to the
        resource identified by instanceName. For more information, see the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.put_instance_public_ports(x_amz_target, request_options=request_options)
        )

    async def reboot_instance(
        self, x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Restarts a specific instance. The reboot instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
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
        return unwrap(await self._with_raw_response.reboot_instance(x_amz_target, request_options=request_options))

    async def setup_instance_https(
        self,
        x_amz_target: XAmzTargetSetupInstanceHttpsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an SSL/TLS certificate that secures traffic for your website. After the certificate is created, it is
        installed on the specified Lightsail instance. If you provide more than one domain name in the request, at least
        one name must be less than or equal to 63 characters in length.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.setup_instance_https(x_amz_target, request_options=request_options))

    async def start_instance(
        self, x_amz_target: XAmzTargetStartInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts a specific Amazon Lightsail instance from a stopped state. To restart an instance, use the reboot
        instance operation. When you start a stopped instance, Lightsail assigns a new public IP address to the
        instance. To use the same IP address after stopping and starting an instance, create a static IP address and
        attach it to the instance. For more information, see the Amazon Lightsail Developer Guide. The start instance
        operation supports tag-based access control via resource tags applied to the resource identified by instance
        name. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(await self._with_raw_response.start_instance(x_amz_target, request_options=request_options))

    async def stop_instance(
        self, x_amz_target: XAmzTargetStopInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Stops a specific Amazon Lightsail instance that is currently running. When you start a stopped instance,
        Lightsail assigns a new public IP address to the instance. To use the same IP address after stopping and
        starting an instance, create a static IP address and attach it to the instance. For more information, see the
        Amazon Lightsail Developer Guide. The stop instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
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
        return unwrap(await self._with_raw_response.stop_instance(x_amz_target, request_options=request_options))

    async def update_instance_metadata_options(
        self,
        x_amz_target: XAmzTargetUpdateInstanceMetadataOptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the Amazon Lightsail instance metadata parameters on a running or stopped instance. When you modify
        the parameters on a running instance, the GetInstance or GetInstances API operation initially responds with a
        state of pending. After the parameter modifications are successfully applied, the state changes to applied in
        subsequent GetInstance or GetInstances API calls. For more information, see Use IMDSv2 with an Amazon Lightsail
        instance in the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.update_instance_metadata_options(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInstancesWithRawResponse:
        return self._with_raw_response


class InstancesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_instances_to_load_balancer(
        self,
        x_amz_target: XAmzTargetAmazonLightsailInstancesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachInstancesToLoadBalancerErrorBody]:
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
                param[XAmzTargetAmazonLightsailInstancesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_instances_to_load_balancer_error_mapper,
            request_options=request_options,
        )

    def close_instance_public_ports(
        self,
        x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CloseInstancePublicPortsErrorBody]:
        """Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based
        access control via resource tags applied to the resource identified by instanceName. For more information, see
        the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CloseInstancePublicPorts"),
            headers=[
                param[XAmzTargetCloseInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=close_instance_public_ports_error_mapper,
            request_options=request_options,
        )

    def create_instances(
        self, x_amz_target: XAmzTargetCreateInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateInstancesErrorBody]:
        """Creates one or more Amazon Lightsail instances. The create instances operation supports tag-based access
        control via request tags. For more information, see the Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstances"),
            headers=[
                param[XAmzTargetCreateInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_instances_error_mapper,
            request_options=request_options,
        )

    def create_instances_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstancesFromSnapshotErrorBody]:
        """Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances
        from snapshot operation supports tag-based access control via request tags and resource tags applied to the
        resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstancesFromSnapshot"),
            headers=[
                param[XAmzTargetCreateInstancesFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_instances_from_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_instance(
        self, x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteInstanceErrorBody]:
        """Deletes an Amazon Lightsail instance. The delete instance operation supports tag-based access control via
        resource tags applied to the resource identified by instance name. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstance"),
            headers=[
                param[XAmzTargetDeleteInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_instance_error_mapper,
            request_options=request_options,
        )

    def detach_instances_from_load_balancer(
        self,
        x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachInstancesFromLoadBalancerErrorBody]:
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
            error_mapper=detach_instances_from_load_balancer_error_mapper,
            request_options=request_options,
        )

    def get_instance(
        self, x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstanceErrorBody]:
        """Returns information about a specific Amazon Lightsail instance, which is a virtual private server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstance"),
            headers=[
                param[XAmzTargetGetInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instance_error_mapper,
            request_options=request_options,
        )

    def get_instance_access_details(
        self,
        x_amz_target: XAmzTargetGetInstanceAccessDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstanceAccessDetailsErrorBody]:
        """Returns temporary SSH keys you can use to connect to a specific virtual private server, or instance. The get
        instance access details operation supports tag-based access control via resource tags applied to the resource
        identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceAccessDetails"),
            headers=[
                param[XAmzTargetGetInstanceAccessDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instance_access_details_error_mapper,
            request_options=request_options,
        )

    def get_instance_metric_data(
        self, x_amz_target: XAmzTargetGetInstanceMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstanceMetricDataErrorBody]:
        """Returns the data points for the specified Amazon Lightsail instance metric, given an instance name. Metrics
        report the utilization of your resources, and the error counts generated by them. Monitor and collect metric
        data regularly to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceMetricData"),
            headers=[
                param[XAmzTargetGetInstanceMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instance_metric_data_error_mapper,
            request_options=request_options,
        )

    def get_instance_port_states(
        self, x_amz_target: XAmzTargetGetInstancePortStatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstancePortStatesErrorBody]:
        """Returns the firewall port states for a specific Amazon Lightsail instance, the IP addresses allowed to
        connect to the instance through the ports, and the protocol.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstancePortStates"),
            headers=[
                param[XAmzTargetGetInstancePortStatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instance_port_states_error_mapper,
            request_options=request_options,
        )

    def get_instance_state(
        self, x_amz_target: XAmzTargetGetInstanceStateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstanceStateErrorBody]:
        """Returns the state of a specific instance. Works on one instance at a time.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceState"),
            headers=[
                param[XAmzTargetGetInstanceStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instance_state_error_mapper,
            request_options=request_options,
        )

    def get_instances(
        self, x_amz_target: XAmzTargetGetInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstancesErrorBody]:
        """Returns information about all Amazon Lightsail virtual private servers, or instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstances"),
            headers=[
                param[XAmzTargetGetInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instances_error_mapper,
            request_options=request_options,
        )

    def open_instance_public_ports(
        self,
        x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OpenInstancePublicPortsErrorBody]:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access
        control via resource tags applied to the resource identified by instanceName. For more information, see the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#OpenInstancePublicPorts"),
            headers=[
                param[XAmzTargetOpenInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=open_instance_public_ports_error_mapper,
            request_options=request_options,
        )

    def put_instance_public_ports(
        self,
        x_amz_target: XAmzTargetPutInstancePublicPortsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutInstancePublicPortsErrorBody]:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. This action also closes all currently open ports that are not
        included in the request. Include all of the ports and the protocols you want to open in your
        PutInstancePublicPortsrequest. Or use the OpenInstancePublicPorts action to open ports without closing currently
        open ports. The PutInstancePublicPorts action supports tag-based access control via resource tags applied to the
        resource identified by instanceName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutInstancePublicPorts"),
            headers=[
                param[XAmzTargetPutInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_instance_public_ports_error_mapper,
            request_options=request_options,
        )

    def reboot_instance(
        self, x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RebootInstanceErrorBody]:
        """Restarts a specific instance. The reboot instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootInstance"),
            headers=[
                param[XAmzTargetRebootInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reboot_instance_error_mapper,
            request_options=request_options,
        )

    def setup_instance_https(
        self, x_amz_target: XAmzTargetSetupInstanceHttpsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetupInstanceHttpsErrorBody]:
        """Creates an SSL/TLS certificate that secures traffic for your website. After the certificate is created, it is
        installed on the specified Lightsail instance. If you provide more than one domain name in the request, at least
        one name must be less than or equal to 63 characters in length.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetupInstanceHttps"),
            headers=[
                param[XAmzTargetSetupInstanceHttpsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=setup_instance_https_error_mapper,
            request_options=request_options,
        )

    def start_instance(
        self, x_amz_target: XAmzTargetStartInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartInstanceErrorBody]:
        """Starts a specific Amazon Lightsail instance from a stopped state. To restart an instance, use the reboot
        instance operation. When you start a stopped instance, Lightsail assigns a new public IP address to the
        instance. To use the same IP address after stopping and starting an instance, create a static IP address and
        attach it to the instance. For more information, see the Amazon Lightsail Developer Guide. The start instance
        operation supports tag-based access control via resource tags applied to the resource identified by instance
        name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartInstance"),
            headers=[
                param[XAmzTargetStartInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_instance_error_mapper,
            request_options=request_options,
        )

    def stop_instance(
        self, x_amz_target: XAmzTargetStopInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopInstanceErrorBody]:
        """Stops a specific Amazon Lightsail instance that is currently running. When you start a stopped instance,
        Lightsail assigns a new public IP address to the instance. To use the same IP address after stopping and
        starting an instance, create a static IP address and attach it to the instance. For more information, see the
        Amazon Lightsail Developer Guide. The stop instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopInstance"),
            headers=[
                param[XAmzTargetStopInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_instance_error_mapper,
            request_options=request_options,
        )

    def update_instance_metadata_options(
        self,
        x_amz_target: XAmzTargetUpdateInstanceMetadataOptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateInstanceMetadataOptionsErrorBody]:
        """Modifies the Amazon Lightsail instance metadata parameters on a running or stopped instance. When you modify
        the parameters on a running instance, the GetInstance or GetInstances API operation initially responds with a
        state of pending. After the parameter modifications are successfully applied, the state changes to applied in
        subsequent GetInstance or GetInstances API calls. For more information, see Use IMDSv2 with an Amazon Lightsail
        instance in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateInstanceMetadataOptions"),
            headers=[
                param[XAmzTargetUpdateInstanceMetadataOptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_instance_metadata_options_error_mapper,
            request_options=request_options,
        )


class AsyncInstancesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_instances_to_load_balancer(
        self,
        x_amz_target: XAmzTargetAmazonLightsailInstancesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachInstancesToLoadBalancerErrorBody]:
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
                param[XAmzTargetAmazonLightsailInstancesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_instances_to_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def close_instance_public_ports(
        self,
        x_amz_target: XAmzTargetCloseInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CloseInstancePublicPortsErrorBody]:
        """Closes ports for a specific Amazon Lightsail instance. The CloseInstancePublicPorts action supports tag-based
        access control via resource tags applied to the resource identified by instanceName. For more information, see
        the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CloseInstancePublicPorts"),
            headers=[
                param[XAmzTargetCloseInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=close_instance_public_ports_error_mapper,
            request_options=request_options,
        )

    async def create_instances(
        self, x_amz_target: XAmzTargetCreateInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateInstancesErrorBody]:
        """Creates one or more Amazon Lightsail instances. The create instances operation supports tag-based access
        control via request tags. For more information, see the Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstances"),
            headers=[
                param[XAmzTargetCreateInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_instances_error_mapper,
            request_options=request_options,
        )

    async def create_instances_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateInstancesFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstancesFromSnapshotErrorBody]:
        """Creates one or more new instances from a manual or automatic snapshot of an instance. The create instances
        from snapshot operation supports tag-based access control via request tags and resource tags applied to the
        resource identified by instance snapshot name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstancesFromSnapshot"),
            headers=[
                param[XAmzTargetCreateInstancesFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_instances_from_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_instance(
        self, x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteInstanceErrorBody]:
        """Deletes an Amazon Lightsail instance. The delete instance operation supports tag-based access control via
        resource tags applied to the resource identified by instance name. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstance"),
            headers=[
                param[XAmzTargetDeleteInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_instance_error_mapper,
            request_options=request_options,
        )

    async def detach_instances_from_load_balancer(
        self,
        x_amz_target: XAmzTargetDetachInstancesFromLoadBalancerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachInstancesFromLoadBalancerErrorBody]:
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
            error_mapper=detach_instances_from_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def get_instance(
        self, x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstanceErrorBody]:
        """Returns information about a specific Amazon Lightsail instance, which is a virtual private server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstance"),
            headers=[
                param[XAmzTargetGetInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_error_mapper,
            request_options=request_options,
        )

    async def get_instance_access_details(
        self,
        x_amz_target: XAmzTargetGetInstanceAccessDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstanceAccessDetailsErrorBody]:
        """Returns temporary SSH keys you can use to connect to a specific virtual private server, or instance. The get
        instance access details operation supports tag-based access control via resource tags applied to the resource
        identified by instance name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceAccessDetails"),
            headers=[
                param[XAmzTargetGetInstanceAccessDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_access_details_error_mapper,
            request_options=request_options,
        )

    async def get_instance_metric_data(
        self,
        x_amz_target: XAmzTargetGetInstanceMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstanceMetricDataErrorBody]:
        """Returns the data points for the specified Amazon Lightsail instance metric, given an instance name. Metrics
        report the utilization of your resources, and the error counts generated by them. Monitor and collect metric
        data regularly to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceMetricData"),
            headers=[
                param[XAmzTargetGetInstanceMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_metric_data_error_mapper,
            request_options=request_options,
        )

    async def get_instance_port_states(
        self,
        x_amz_target: XAmzTargetGetInstancePortStatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstancePortStatesErrorBody]:
        """Returns the firewall port states for a specific Amazon Lightsail instance, the IP addresses allowed to
        connect to the instance through the ports, and the protocol.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstancePortStates"),
            headers=[
                param[XAmzTargetGetInstancePortStatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_port_states_error_mapper,
            request_options=request_options,
        )

    async def get_instance_state(
        self, x_amz_target: XAmzTargetGetInstanceStateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstanceStateErrorBody]:
        """Returns the state of a specific instance. Works on one instance at a time.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstanceState"),
            headers=[
                param[XAmzTargetGetInstanceStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_state_error_mapper,
            request_options=request_options,
        )

    async def get_instances(
        self, x_amz_target: XAmzTargetGetInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstancesErrorBody]:
        """Returns information about all Amazon Lightsail virtual private servers, or instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstances"),
            headers=[
                param[XAmzTargetGetInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instances_error_mapper,
            request_options=request_options,
        )

    async def open_instance_public_ports(
        self,
        x_amz_target: XAmzTargetOpenInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OpenInstancePublicPortsErrorBody]:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. The OpenInstancePublicPorts action supports tag-based access
        control via resource tags applied to the resource identified by instanceName. For more information, see the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#OpenInstancePublicPorts"),
            headers=[
                param[XAmzTargetOpenInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=open_instance_public_ports_error_mapper,
            request_options=request_options,
        )

    async def put_instance_public_ports(
        self,
        x_amz_target: XAmzTargetPutInstancePublicPortsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutInstancePublicPortsErrorBody]:
        """Opens ports for a specific Amazon Lightsail instance, and specifies the IP addresses allowed to connect to
        the instance through the ports, and the protocol. This action also closes all currently open ports that are not
        included in the request. Include all of the ports and the protocols you want to open in your
        PutInstancePublicPortsrequest. Or use the OpenInstancePublicPorts action to open ports without closing currently
        open ports. The PutInstancePublicPorts action supports tag-based access control via resource tags applied to the
        resource identified by instanceName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutInstancePublicPorts"),
            headers=[
                param[XAmzTargetPutInstancePublicPortsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_instance_public_ports_error_mapper,
            request_options=request_options,
        )

    async def reboot_instance(
        self, x_amz_target: XAmzTargetRebootInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RebootInstanceErrorBody]:
        """Restarts a specific instance. The reboot instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootInstance"),
            headers=[
                param[XAmzTargetRebootInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reboot_instance_error_mapper,
            request_options=request_options,
        )

    async def setup_instance_https(
        self,
        x_amz_target: XAmzTargetSetupInstanceHttpsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetupInstanceHttpsErrorBody]:
        """Creates an SSL/TLS certificate that secures traffic for your website. After the certificate is created, it is
        installed on the specified Lightsail instance. If you provide more than one domain name in the request, at least
        one name must be less than or equal to 63 characters in length.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetupInstanceHttps"),
            headers=[
                param[XAmzTargetSetupInstanceHttpsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=setup_instance_https_error_mapper,
            request_options=request_options,
        )

    async def start_instance(
        self, x_amz_target: XAmzTargetStartInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartInstanceErrorBody]:
        """Starts a specific Amazon Lightsail instance from a stopped state. To restart an instance, use the reboot
        instance operation. When you start a stopped instance, Lightsail assigns a new public IP address to the
        instance. To use the same IP address after stopping and starting an instance, create a static IP address and
        attach it to the instance. For more information, see the Amazon Lightsail Developer Guide. The start instance
        operation supports tag-based access control via resource tags applied to the resource identified by instance
        name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartInstance"),
            headers=[
                param[XAmzTargetStartInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_instance_error_mapper,
            request_options=request_options,
        )

    async def stop_instance(
        self, x_amz_target: XAmzTargetStopInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopInstanceErrorBody]:
        """Stops a specific Amazon Lightsail instance that is currently running. When you start a stopped instance,
        Lightsail assigns a new public IP address to the instance. To use the same IP address after stopping and
        starting an instance, create a static IP address and attach it to the instance. For more information, see the
        Amazon Lightsail Developer Guide. The stop instance operation supports tag-based access control via resource
        tags applied to the resource identified by instance name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopInstance"),
            headers=[
                param[XAmzTargetStopInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_instance_error_mapper,
            request_options=request_options,
        )

    async def update_instance_metadata_options(
        self,
        x_amz_target: XAmzTargetUpdateInstanceMetadataOptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateInstanceMetadataOptionsErrorBody]:
        """Modifies the Amazon Lightsail instance metadata parameters on a running or stopped instance. When you modify
        the parameters on a running instance, the GetInstance or GetInstances API operation initially responds with a
        state of pending. After the parameter modifications are successfully applied, the state changes to applied in
        subsequent GetInstance or GetInstances API calls. For more information, see Use IMDSv2 with an Amazon Lightsail
        instance in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateInstanceMetadataOptions"),
            headers=[
                param[XAmzTargetUpdateInstanceMetadataOptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_instance_metadata_options_error_mapper,
            request_options=request_options,
        )
