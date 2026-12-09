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
from ..errors.create_cloud_formation_stack_error import (
    CreateCloudFormationStackErrorBody,
    create_cloud_formation_stack_error_mapper,
)
from ..errors.create_gui_session_access_details_error import (
    CreateGuiSessionAccessDetailsErrorBody,
    create_gui_session_access_details_error_mapper,
)
from ..errors.delete_known_host_keys_error import DeleteKnownHostKeysErrorBody, delete_known_host_keys_error_mapper
from ..errors.disable_add_on_error import DisableAddOnErrorBody, disable_add_on_error_mapper
from ..errors.enable_add_on_error import EnableAddOnErrorBody, enable_add_on_error_mapper
from ..errors.get_active_names_error import GetActiveNamesErrorBody, get_active_names_error_mapper
from ..errors.get_cloud_formation_stack_records_error import (
    GetCloudFormationStackRecordsErrorBody,
    get_cloud_formation_stack_records_error_mapper,
)
from ..errors.get_profile_error import GetProfileErrorBody, get_profile_error_mapper
from ..errors.is_vpc_peered_error import IsVpcPeeredErrorBody, is_vpc_peered_error_mapper
from ..errors.peer_vpc_error import PeerVpcErrorBody, peer_vpc_error_mapper
from ..errors.set_ip_address_type_error import SetIpAddressTypeErrorBody, set_ip_address_type_error_mapper
from ..errors.start_gui_session_error import StartGuiSessionErrorBody, start_gui_session_error_mapper
from ..errors.stop_gui_session_error import StopGuiSessionErrorBody, stop_gui_session_error_mapper
from ..errors.unpeer_vpc_error import UnpeerVpcErrorBody, unpeer_vpc_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_create_cloud_formation_stack import XAmzTargetCreateCloudFormationStackOrStr
from ..models.enums.x_amz_target_create_gui_session_access_details import XAmzTargetCreateGuiSessionAccessDetailsOrStr
from ..models.enums.x_amz_target_delete_known_host_keys import XAmzTargetDeleteKnownHostKeysOrStr
from ..models.enums.x_amz_target_disable_add_on import XAmzTargetDisableAddOnOrStr
from ..models.enums.x_amz_target_enable_add_on import XAmzTargetEnableAddOnOrStr
from ..models.enums.x_amz_target_get_active_names import XAmzTargetGetActiveNamesOrStr
from ..models.enums.x_amz_target_get_cloud_formation_stack_records import XAmzTargetGetCloudFormationStackRecordsOrStr
from ..models.enums.x_amz_target_get_profile import XAmzTargetGetProfileOrStr
from ..models.enums.x_amz_target_peer_vpc import XAmzTargetPeerVpcOrStr
from ..models.enums.x_amz_target_set_ip_address_type import XAmzTargetSetIpAddressTypeOrStr
from ..models.enums.x_amz_target_start_gui_session import XAmzTargetStartGuiSessionOrStr
from ..models.enums.x_amz_target_stop_gui_session import XAmzTargetStopGuiSessionOrStr
from ..models.enums.x_amz_target_unpeer_vpc import XAmzTargetUnpeerVpcOrStr
from ..server.server import Server


class Account:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountWithRawResponse(client, server, auth)

    def create_cloud_formation_stack(
        self,
        x_amz_target: XAmzTargetCreateCloudFormationStackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an AWS CloudFormation stack, which creates a new Amazon EC2 instance from an exported Amazon
        Lightsail snapshot. This operation results in a CloudFormation stack record that can be used to track the AWS
        CloudFormation stack created. Use the get cloud formation stack records operation to get a list of the
        CloudFormation stacks created. Wait until after your new Amazon EC2 instance is created before running the
        create cloud formation stack operation again with the same export snapshot record.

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
            self._with_raw_response.create_cloud_formation_stack(x_amz_target, request_options=request_options)
        )

    def create_gui_session_access_details(
        self,
        x_amz_target: XAmzTargetCreateGuiSessionAccessDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates two URLs that are used to access a virtual computer’s graphical user interface (GUI) session. The
        primary URL initiates a web-based Amazon DCV session to the virtual computer's application. The secondary URL
        initiates a web-based Amazon DCV session to the virtual computer's operating session. Use StartGUISession to
        open the session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_gui_session_access_details(x_amz_target, request_options=request_options)
        )

    def delete_known_host_keys(
        self, x_amz_target: XAmzTargetDeleteKnownHostKeysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the known host key or certificate used by the Amazon Lightsail browser-based SSH or RDP clients to
        authenticate an instance. This operation enables the Lightsail browser-based SSH or RDP clients to connect to
        the instance after a host key mismatch. Perform this operation only if you were expecting the host key or
        certificate mismatch or if you are familiar with the new host key or certificate on the instance. For more
        information, see Troubleshooting connection issues when using the Amazon Lightsail browser-based SSH or RDP
        client.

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
        return unwrap(self._with_raw_response.delete_known_host_keys(x_amz_target, request_options=request_options))

    def disable_add_on(
        self, x_amz_target: XAmzTargetDisableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disables an add-on for an Amazon Lightsail resource. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_add_on(x_amz_target, request_options=request_options))

    def enable_add_on(
        self, x_amz_target: XAmzTargetEnableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables or modifies an add-on for an Amazon Lightsail resource. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_add_on(x_amz_target, request_options=request_options))

    def get_active_names(
        self, x_amz_target: XAmzTargetGetActiveNamesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the names of all active (not deleted) resources.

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
        return unwrap(self._with_raw_response.get_active_names(x_amz_target, request_options=request_options))

    def get_cloud_formation_stack_records(
        self,
        x_amz_target: XAmzTargetGetCloudFormationStackRecordsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the CloudFormation stack record created as a result of the create cloud formation stack operation. An
        AWS CloudFormation stack is used to create a new Amazon EC2 instance from an exported Lightsail snapshot.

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
            self._with_raw_response.get_cloud_formation_stack_records(x_amz_target, request_options=request_options)
        )

    def get_profile(
        self, x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the profile of the Amazon Lightsail account that makes the request. The response
        includes the profile type and, for accounts enrolled in the Lightsail partner program, the partner membership
        details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException InvalidInputException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_profile(x_amz_target, request_options=request_options))

    def is_vpc_peered(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a Boolean value indicating whether your Lightsail VPC is peered.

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
        return unwrap(self._with_raw_response.is_vpc_peered(x_amz_target, request_options=request_options))

    def peer_vpc(
        self, x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Peers the Lightsail VPC with the user's default VPC.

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
        return unwrap(self._with_raw_response.peer_vpc(x_amz_target, request_options=request_options))

    def set_ip_address_type(
        self, x_amz_target: XAmzTargetSetIpAddressTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets the IP address type for an Amazon Lightsail resource. Use this action to enable dual-stack for a
        resource, which enables IPv4 and IPv6 for the specified resource. Alternately, you can use this action to
        disable dual-stack, and enable IPv4 only.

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
        return unwrap(self._with_raw_response.set_ip_address_type(x_amz_target, request_options=request_options))

    def start_gui_session(
        self, x_amz_target: XAmzTargetStartGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Initiates a graphical user interface (GUI) session that’s used to access a virtual computer’s operating
        system and application. The session will be active for 1 hour. Use this action to resume the session after it
        expires.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_gui_session(x_amz_target, request_options=request_options))

    def stop_gui_session(
        self, x_amz_target: XAmzTargetStopGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Terminates a web-based Amazon DCV session that’s used to access a virtual computer’s operating system or
        application. The session will close and any unsaved data will be lost.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_gui_session(x_amz_target, request_options=request_options))

    def unpeer_vpc(
        self, x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Unpeers the Lightsail VPC from the user's default VPC.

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
        return unwrap(self._with_raw_response.unpeer_vpc(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AccountWithRawResponse:
        return self._with_raw_response


class AsyncAccount:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountWithRawResponse(client, server, auth)

    async def create_cloud_formation_stack(
        self,
        x_amz_target: XAmzTargetCreateCloudFormationStackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an AWS CloudFormation stack, which creates a new Amazon EC2 instance from an exported Amazon
        Lightsail snapshot. This operation results in a CloudFormation stack record that can be used to track the AWS
        CloudFormation stack created. Use the get cloud formation stack records operation to get a list of the
        CloudFormation stacks created. Wait until after your new Amazon EC2 instance is created before running the
        create cloud formation stack operation again with the same export snapshot record.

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
            await self._with_raw_response.create_cloud_formation_stack(x_amz_target, request_options=request_options)
        )

    async def create_gui_session_access_details(
        self,
        x_amz_target: XAmzTargetCreateGuiSessionAccessDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates two URLs that are used to access a virtual computer’s graphical user interface (GUI) session. The
        primary URL initiates a web-based Amazon DCV session to the virtual computer's application. The secondary URL
        initiates a web-based Amazon DCV session to the virtual computer's operating session. Use StartGUISession to
        open the session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_gui_session_access_details(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_known_host_keys(
        self,
        x_amz_target: XAmzTargetDeleteKnownHostKeysOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the known host key or certificate used by the Amazon Lightsail browser-based SSH or RDP clients to
        authenticate an instance. This operation enables the Lightsail browser-based SSH or RDP clients to connect to
        the instance after a host key mismatch. Perform this operation only if you were expecting the host key or
        certificate mismatch or if you are familiar with the new host key or certificate on the instance. For more
        information, see Troubleshooting connection issues when using the Amazon Lightsail browser-based SSH or RDP
        client.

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
            await self._with_raw_response.delete_known_host_keys(x_amz_target, request_options=request_options)
        )

    async def disable_add_on(
        self, x_amz_target: XAmzTargetDisableAddOnOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Disables an add-on for an Amazon Lightsail resource. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_add_on(x_amz_target, request_options=request_options))

    async def enable_add_on(
        self, x_amz_target: XAmzTargetEnableAddOnOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Enables or modifies an add-on for an Amazon Lightsail resource. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_add_on(x_amz_target, request_options=request_options))

    async def get_active_names(
        self, x_amz_target: XAmzTargetGetActiveNamesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the names of all active (not deleted) resources.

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
        return unwrap(await self._with_raw_response.get_active_names(x_amz_target, request_options=request_options))

    async def get_cloud_formation_stack_records(
        self,
        x_amz_target: XAmzTargetGetCloudFormationStackRecordsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the CloudFormation stack record created as a result of the create cloud formation stack operation. An
        AWS CloudFormation stack is used to create a new Amazon EC2 instance from an exported Lightsail snapshot.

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
            await self._with_raw_response.get_cloud_formation_stack_records(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_profile(
        self, x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the profile of the Amazon Lightsail account that makes the request. The response
        includes the profile type and, for accounts enrolled in the Lightsail partner program, the partner membership
        details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException InvalidInputException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_profile(x_amz_target, request_options=request_options))

    async def is_vpc_peered(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a Boolean value indicating whether your Lightsail VPC is peered.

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
        return unwrap(await self._with_raw_response.is_vpc_peered(x_amz_target, request_options=request_options))

    async def peer_vpc(
        self, x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Peers the Lightsail VPC with the user's default VPC.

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
        return unwrap(await self._with_raw_response.peer_vpc(x_amz_target, request_options=request_options))

    async def set_ip_address_type(
        self, x_amz_target: XAmzTargetSetIpAddressTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Sets the IP address type for an Amazon Lightsail resource. Use this action to enable dual-stack for a
        resource, which enables IPv4 and IPv6 for the specified resource. Alternately, you can use this action to
        disable dual-stack, and enable IPv4 only.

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
        return unwrap(await self._with_raw_response.set_ip_address_type(x_amz_target, request_options=request_options))

    async def start_gui_session(
        self, x_amz_target: XAmzTargetStartGuiSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Initiates a graphical user interface (GUI) session that’s used to access a virtual computer’s operating
        system and application. The session will be active for 1 hour. Use this action to resume the session after it
        expires.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_gui_session(x_amz_target, request_options=request_options))

    async def stop_gui_session(
        self, x_amz_target: XAmzTargetStopGuiSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Terminates a web-based Amazon DCV session that’s used to access a virtual computer’s operating system or
        application. The session will close and any unsaved data will be lost.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_gui_session(x_amz_target, request_options=request_options))

    async def unpeer_vpc(
        self, x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Unpeers the Lightsail VPC from the user's default VPC.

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
        return unwrap(await self._with_raw_response.unpeer_vpc(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccountWithRawResponse:
        return self._with_raw_response


class AccountWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cloud_formation_stack(
        self,
        x_amz_target: XAmzTargetCreateCloudFormationStackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCloudFormationStackErrorBody]:
        """Creates an AWS CloudFormation stack, which creates a new Amazon EC2 instance from an exported Amazon
        Lightsail snapshot. This operation results in a CloudFormation stack record that can be used to track the AWS
        CloudFormation stack created. Use the get cloud formation stack records operation to get a list of the
        CloudFormation stacks created. Wait until after your new Amazon EC2 instance is created before running the
        create cloud formation stack operation again with the same export snapshot record.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCloudFormationStack"),
            headers=[
                param[XAmzTargetCreateCloudFormationStackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cloud_formation_stack_error_mapper,
            request_options=request_options,
        )

    def create_gui_session_access_details(
        self,
        x_amz_target: XAmzTargetCreateGuiSessionAccessDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGuiSessionAccessDetailsErrorBody]:
        """Creates two URLs that are used to access a virtual computer’s graphical user interface (GUI) session. The
        primary URL initiates a web-based Amazon DCV session to the virtual computer's application. The secondary URL
        initiates a web-based Amazon DCV session to the virtual computer's operating session. Use StartGUISession to
        open the session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGUISessionAccessDetails"),
            headers=[
                param[XAmzTargetCreateGuiSessionAccessDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_gui_session_access_details_error_mapper,
            request_options=request_options,
        )

    def delete_known_host_keys(
        self, x_amz_target: XAmzTargetDeleteKnownHostKeysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteKnownHostKeysErrorBody]:
        """Deletes the known host key or certificate used by the Amazon Lightsail browser-based SSH or RDP clients to
        authenticate an instance. This operation enables the Lightsail browser-based SSH or RDP clients to connect to
        the instance after a host key mismatch. Perform this operation only if you were expecting the host key or
        certificate mismatch or if you are familiar with the new host key or certificate on the instance. For more
        information, see Troubleshooting connection issues when using the Amazon Lightsail browser-based SSH or RDP
        client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteKnownHostKeys"),
            headers=[
                param[XAmzTargetDeleteKnownHostKeysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_known_host_keys_error_mapper,
            request_options=request_options,
        )

    def disable_add_on(
        self, x_amz_target: XAmzTargetDisableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableAddOnErrorBody]:
        """Disables an add-on for an Amazon Lightsail resource. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableAddOn"),
            headers=[
                param[XAmzTargetDisableAddOnOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_add_on_error_mapper,
            request_options=request_options,
        )

    def enable_add_on(
        self, x_amz_target: XAmzTargetEnableAddOnOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableAddOnErrorBody]:
        """Enables or modifies an add-on for an Amazon Lightsail resource. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableAddOn"),
            headers=[
                param[XAmzTargetEnableAddOnOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_add_on_error_mapper,
            request_options=request_options,
        )

    def get_active_names(
        self, x_amz_target: XAmzTargetGetActiveNamesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetActiveNamesErrorBody]:
        """Returns the names of all active (not deleted) resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetActiveNames"),
            headers=[
                param[XAmzTargetGetActiveNamesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_active_names_error_mapper,
            request_options=request_options,
        )

    def get_cloud_formation_stack_records(
        self,
        x_amz_target: XAmzTargetGetCloudFormationStackRecordsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCloudFormationStackRecordsErrorBody]:
        """Returns the CloudFormation stack record created as a result of the create cloud formation stack operation. An
        AWS CloudFormation stack is used to create a new Amazon EC2 instance from an exported Lightsail snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCloudFormationStackRecords"),
            headers=[
                param[XAmzTargetGetCloudFormationStackRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cloud_formation_stack_records_error_mapper,
            request_options=request_options,
        )

    def get_profile(
        self, x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProfileErrorBody]:
        """Returns information about the profile of the Amazon Lightsail account that makes the request. The response
        includes the profile type and, for accounts enrolled in the Lightsail partner program, the partner membership
        details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetProfile"),
            headers=[
                param[XAmzTargetGetProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )

    def is_vpc_peered(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, IsVpcPeeredErrorBody]:
        """Returns a Boolean value indicating whether your Lightsail VPC is peered.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#IsVpcPeered"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=is_vpc_peered_error_mapper,
            request_options=request_options,
        )

    def peer_vpc(
        self, x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PeerVpcErrorBody]:
        """Peers the Lightsail VPC with the user's default VPC.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PeerVpc"),
            headers=[
                param[XAmzTargetPeerVpcOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=peer_vpc_error_mapper,
            request_options=request_options,
        )

    def set_ip_address_type(
        self, x_amz_target: XAmzTargetSetIpAddressTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetIpAddressTypeErrorBody]:
        """Sets the IP address type for an Amazon Lightsail resource. Use this action to enable dual-stack for a
        resource, which enables IPv4 and IPv6 for the specified resource. Alternately, you can use this action to
        disable dual-stack, and enable IPv4 only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetIpAddressType"),
            headers=[
                param[XAmzTargetSetIpAddressTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_ip_address_type_error_mapper,
            request_options=request_options,
        )

    def start_gui_session(
        self, x_amz_target: XAmzTargetStartGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartGuiSessionErrorBody]:
        """Initiates a graphical user interface (GUI) session that’s used to access a virtual computer’s operating
        system and application. The session will be active for 1 hour. Use this action to resume the session after it
        expires.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartGUISession"),
            headers=[
                param[XAmzTargetStartGuiSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_gui_session_error_mapper,
            request_options=request_options,
        )

    def stop_gui_session(
        self, x_amz_target: XAmzTargetStopGuiSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopGuiSessionErrorBody]:
        """Terminates a web-based Amazon DCV session that’s used to access a virtual computer’s operating system or
        application. The session will close and any unsaved data will be lost.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopGUISession"),
            headers=[
                param[XAmzTargetStopGuiSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_gui_session_error_mapper,
            request_options=request_options,
        )

    def unpeer_vpc(
        self, x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnpeerVpcErrorBody]:
        """Unpeers the Lightsail VPC from the user's default VPC.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnpeerVpc"),
            headers=[
                param[XAmzTargetUnpeerVpcOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=unpeer_vpc_error_mapper,
            request_options=request_options,
        )


class AsyncAccountWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cloud_formation_stack(
        self,
        x_amz_target: XAmzTargetCreateCloudFormationStackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCloudFormationStackErrorBody]:
        """Creates an AWS CloudFormation stack, which creates a new Amazon EC2 instance from an exported Amazon
        Lightsail snapshot. This operation results in a CloudFormation stack record that can be used to track the AWS
        CloudFormation stack created. Use the get cloud formation stack records operation to get a list of the
        CloudFormation stacks created. Wait until after your new Amazon EC2 instance is created before running the
        create cloud formation stack operation again with the same export snapshot record.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCloudFormationStack"),
            headers=[
                param[XAmzTargetCreateCloudFormationStackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cloud_formation_stack_error_mapper,
            request_options=request_options,
        )

    async def create_gui_session_access_details(
        self,
        x_amz_target: XAmzTargetCreateGuiSessionAccessDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGuiSessionAccessDetailsErrorBody]:
        """Creates two URLs that are used to access a virtual computer’s graphical user interface (GUI) session. The
        primary URL initiates a web-based Amazon DCV session to the virtual computer's application. The secondary URL
        initiates a web-based Amazon DCV session to the virtual computer's operating session. Use StartGUISession to
        open the session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGUISessionAccessDetails"),
            headers=[
                param[XAmzTargetCreateGuiSessionAccessDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_gui_session_access_details_error_mapper,
            request_options=request_options,
        )

    async def delete_known_host_keys(
        self,
        x_amz_target: XAmzTargetDeleteKnownHostKeysOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteKnownHostKeysErrorBody]:
        """Deletes the known host key or certificate used by the Amazon Lightsail browser-based SSH or RDP clients to
        authenticate an instance. This operation enables the Lightsail browser-based SSH or RDP clients to connect to
        the instance after a host key mismatch. Perform this operation only if you were expecting the host key or
        certificate mismatch or if you are familiar with the new host key or certificate on the instance. For more
        information, see Troubleshooting connection issues when using the Amazon Lightsail browser-based SSH or RDP
        client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteKnownHostKeys"),
            headers=[
                param[XAmzTargetDeleteKnownHostKeysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_known_host_keys_error_mapper,
            request_options=request_options,
        )

    async def disable_add_on(
        self, x_amz_target: XAmzTargetDisableAddOnOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableAddOnErrorBody]:
        """Disables an add-on for an Amazon Lightsail resource. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableAddOn"),
            headers=[
                param[XAmzTargetDisableAddOnOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_add_on_error_mapper,
            request_options=request_options,
        )

    async def enable_add_on(
        self, x_amz_target: XAmzTargetEnableAddOnOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableAddOnErrorBody]:
        """Enables or modifies an add-on for an Amazon Lightsail resource. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableAddOn"),
            headers=[
                param[XAmzTargetEnableAddOnOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_add_on_error_mapper,
            request_options=request_options,
        )

    async def get_active_names(
        self, x_amz_target: XAmzTargetGetActiveNamesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetActiveNamesErrorBody]:
        """Returns the names of all active (not deleted) resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetActiveNames"),
            headers=[
                param[XAmzTargetGetActiveNamesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_active_names_error_mapper,
            request_options=request_options,
        )

    async def get_cloud_formation_stack_records(
        self,
        x_amz_target: XAmzTargetGetCloudFormationStackRecordsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCloudFormationStackRecordsErrorBody]:
        """Returns the CloudFormation stack record created as a result of the create cloud formation stack operation. An
        AWS CloudFormation stack is used to create a new Amazon EC2 instance from an exported Lightsail snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCloudFormationStackRecords"),
            headers=[
                param[XAmzTargetGetCloudFormationStackRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cloud_formation_stack_records_error_mapper,
            request_options=request_options,
        )

    async def get_profile(
        self, x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProfileErrorBody]:
        """Returns information about the profile of the Amazon Lightsail account that makes the request. The response
        includes the profile type and, for accounts enrolled in the Lightsail partner program, the partner membership
        details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetProfile"),
            headers=[
                param[XAmzTargetGetProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )

    async def is_vpc_peered(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, IsVpcPeeredErrorBody]:
        """Returns a Boolean value indicating whether your Lightsail VPC is peered.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#IsVpcPeered"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=is_vpc_peered_error_mapper,
            request_options=request_options,
        )

    async def peer_vpc(
        self, x_amz_target: XAmzTargetPeerVpcOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PeerVpcErrorBody]:
        """Peers the Lightsail VPC with the user's default VPC.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PeerVpc"),
            headers=[
                param[XAmzTargetPeerVpcOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=peer_vpc_error_mapper,
            request_options=request_options,
        )

    async def set_ip_address_type(
        self, x_amz_target: XAmzTargetSetIpAddressTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetIpAddressTypeErrorBody]:
        """Sets the IP address type for an Amazon Lightsail resource. Use this action to enable dual-stack for a
        resource, which enables IPv4 and IPv6 for the specified resource. Alternately, you can use this action to
        disable dual-stack, and enable IPv4 only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetIpAddressType"),
            headers=[
                param[XAmzTargetSetIpAddressTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_ip_address_type_error_mapper,
            request_options=request_options,
        )

    async def start_gui_session(
        self, x_amz_target: XAmzTargetStartGuiSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartGuiSessionErrorBody]:
        """Initiates a graphical user interface (GUI) session that’s used to access a virtual computer’s operating
        system and application. The session will be active for 1 hour. Use this action to resume the session after it
        expires.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartGUISession"),
            headers=[
                param[XAmzTargetStartGuiSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_gui_session_error_mapper,
            request_options=request_options,
        )

    async def stop_gui_session(
        self, x_amz_target: XAmzTargetStopGuiSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopGuiSessionErrorBody]:
        """Terminates a web-based Amazon DCV session that’s used to access a virtual computer’s operating system or
        application. The session will close and any unsaved data will be lost.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopGUISession"),
            headers=[
                param[XAmzTargetStopGuiSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_gui_session_error_mapper,
            request_options=request_options,
        )

    async def unpeer_vpc(
        self, x_amz_target: XAmzTargetUnpeerVpcOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnpeerVpcErrorBody]:
        """Unpeers the Lightsail VPC from the user's default VPC.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnpeerVpc"),
            headers=[
                param[XAmzTargetUnpeerVpcOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=unpeer_vpc_error_mapper,
            request_options=request_options,
        )
