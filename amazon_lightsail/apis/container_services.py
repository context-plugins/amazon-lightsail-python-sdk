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
from ..errors.create_container_service_deployment_error import (
    CreateContainerServiceDeploymentErrorBody,
    create_container_service_deployment_error_mapper,
)
from ..errors.create_container_service_error import (
    CreateContainerServiceErrorBody,
    create_container_service_error_mapper,
)
from ..errors.create_container_service_registry_login_error import (
    CreateContainerServiceRegistryLoginErrorBody,
    create_container_service_registry_login_error_mapper,
)
from ..errors.delete_container_image_error import DeleteContainerImageErrorBody, delete_container_image_error_mapper
from ..errors.delete_container_service_error import (
    DeleteContainerServiceErrorBody,
    delete_container_service_error_mapper,
)
from ..errors.get_container_api_metadata_error import (
    GetContainerApiMetadataErrorBody,
    get_container_api_metadata_error_mapper,
)
from ..errors.get_container_images_error import GetContainerImagesErrorBody, get_container_images_error_mapper
from ..errors.get_container_log_error import GetContainerLogErrorBody, get_container_log_error_mapper
from ..errors.get_container_service_deployments_error import (
    GetContainerServiceDeploymentsErrorBody,
    get_container_service_deployments_error_mapper,
)
from ..errors.get_container_service_metric_data_error import (
    GetContainerServiceMetricDataErrorBody,
    get_container_service_metric_data_error_mapper,
)
from ..errors.get_container_service_powers_error import (
    GetContainerServicePowersErrorBody,
    get_container_service_powers_error_mapper,
)
from ..errors.get_container_services_error import GetContainerServicesErrorBody, get_container_services_error_mapper
from ..errors.register_container_image_error import (
    RegisterContainerImageErrorBody,
    register_container_image_error_mapper,
)
from ..errors.update_container_service_error import (
    UpdateContainerServiceErrorBody,
    update_container_service_error_mapper,
)
from ..models.enums.x_amz_target_amazon_lightsail_container_services_api import (
    XAmzTargetAmazonLightsailContainerServicesApiOrStr,
)
from ..models.enums.x_amz_target_create_container_service_deployment import (
    XAmzTargetCreateContainerServiceDeploymentOrStr,
)
from ..models.enums.x_amz_target_create_container_service_registry_login import (
    XAmzTargetCreateContainerServiceRegistryLoginOrStr,
)
from ..models.enums.x_amz_target_delete_container_image import XAmzTargetDeleteContainerImageOrStr
from ..models.enums.x_amz_target_delete_container_service import XAmzTargetDeleteContainerServiceOrStr
from ..models.enums.x_amz_target_get_container_api_metadata import XAmzTargetGetContainerApiMetadataOrStr
from ..models.enums.x_amz_target_get_container_images import XAmzTargetGetContainerImagesOrStr
from ..models.enums.x_amz_target_get_container_log import XAmzTargetGetContainerLogOrStr
from ..models.enums.x_amz_target_get_container_service_deployments import XAmzTargetGetContainerServiceDeploymentsOrStr
from ..models.enums.x_amz_target_get_container_service_metric_data import XAmzTargetGetContainerServiceMetricDataOrStr
from ..models.enums.x_amz_target_get_container_service_powers import XAmzTargetGetContainerServicePowersOrStr
from ..models.enums.x_amz_target_get_container_services import XAmzTargetGetContainerServicesOrStr
from ..models.enums.x_amz_target_register_container_image import XAmzTargetRegisterContainerImageOrStr
from ..models.enums.x_amz_target_update_container_service import XAmzTargetUpdateContainerServiceOrStr
from ..server.server import Server


class ContainerServices:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContainerServicesWithRawResponse(client, server, auth)

    def create_container_service(
        self,
        x_amz_target: XAmzTargetAmazonLightsailContainerServicesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Lightsail container service. A Lightsail container service is a compute resource to which
        you can deploy containers. For more information, see Container services in Amazon Lightsail in the Lightsail Dev
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_container_service(x_amz_target, request_options=request_options))

    def create_container_service_deployment(
        self,
        x_amz_target: XAmzTargetCreateContainerServiceDeploymentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a deployment for your Amazon Lightsail container service. A deployment specifies the containers that
        will be launched on the container service and their settings, such as the ports to open, the environment
        variables to apply, and the launch command to run. It also specifies the container that will serve as the public
        endpoint of the deployment and its settings, such as the HTTP or HTTPS port to use, and the health check
        configuration. You can deploy containers to your container service using container images from a public registry
        such as Amazon ECR Public, or from your local machine. For more information, see Creating container images for
        your Amazon Lightsail container services in the Amazon Lightsail Developer Guide.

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
            self._with_raw_response.create_container_service_deployment(x_amz_target, request_options=request_options)
        )

    def create_container_service_registry_login(
        self,
        x_amz_target: XAmzTargetCreateContainerServiceRegistryLoginOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a temporary set of log in credentials that you can use to log in to the Docker process on your local
        machine. After you're logged in, you can use the native Docker commands to push your local container images to
        the container image registry of your Amazon Lightsail account so that you can use them with your Lightsail
        container service. The log in credentials expire 12 hours after they are created, at which point you will need
        to create a new set of log in credentials. You can only push container images to the container service registry
        of your Lightsail account. You cannot pull container images or perform any other container image management
        actions on the container service registry. After you push your container images to the container image registry
        of your Lightsail account, use the RegisterContainerImage action to register the pushed images to a specific
        Lightsail container service. This action is not required if you install and use the Lightsail Control
        (lightsailctl) plugin to push container images to your Lightsail container service. For more information, see
        Pushing and managing container images on your Amazon Lightsail container services in the Amazon Lightsail Dev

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
            self._with_raw_response.create_container_service_registry_login(
                x_amz_target, request_options=request_options
            ),
        )

    def delete_container_image(
        self, x_amz_target: XAmzTargetDeleteContainerImageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a container image that is registered to your Amazon Lightsail container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_container_image(x_amz_target, request_options=request_options))

    def delete_container_service(
        self,
        x_amz_target: XAmzTargetDeleteContainerServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes your Amazon Lightsail container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_container_service(x_amz_target, request_options=request_options))

    def get_container_api_metadata(
        self,
        x_amz_target: XAmzTargetGetContainerApiMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about Amazon Lightsail containers, such as the current version of the Lightsail Control
        (lightsailctl) plugin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException RegionSetupInProgressException ServiceException UnauthenticatedException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_container_api_metadata(x_amz_target, request_options=request_options))

    def get_container_images(
        self, x_amz_target: XAmzTargetGetContainerImagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the container images that are registered to your Amazon Lightsail container service. If you created a
        deployment on your Lightsail container service that uses container images from a public registry like Docker
        Hub, those images are not returned as part of this action. Those images are not registered to your Lightsail
        container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_container_images(x_amz_target, request_options=request_options))

    def get_container_log(
        self, x_amz_target: XAmzTargetGetContainerLogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the log events of a container of your Amazon Lightsail container service. If your container service
        has more than one node (i.e., a scale greater than 1), then the log events that are returned for the specified
        container are merged from all nodes on your container service. Container logs are retained for a certain amount
        of time. For more information, see Amazon Lightsail endpoints and quotas in the Amazon Web Services General
        Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_container_log(x_amz_target, request_options=request_options))

    def get_container_service_deployments(
        self,
        x_amz_target: XAmzTargetGetContainerServiceDeploymentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the deployments for your Amazon Lightsail container service A deployment specifies the settings, such
        as the ports and launch command, of containers that are deployed to your container service. The deployments are
        ordered by version in ascending order. The newest version is listed at the top of the response. A set number of
        deployments are kept before the oldest one is replaced with the newest one. For more information, see Amazon
        Lightsail endpoints and quotas in the Amazon Web Services General Reference.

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
            self._with_raw_response.get_container_service_deployments(x_amz_target, request_options=request_options)
        )

    def get_container_service_metric_data(
        self,
        x_amz_target: XAmzTargetGetContainerServiceMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data points of a specific metric of your Amazon Lightsail container service. Metrics report the
        utilization of your resources. Monitor and collect metric data regularly to maintain the reliability,
        availability, and performance of your resources.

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
            self._with_raw_response.get_container_service_metric_data(x_amz_target, request_options=request_options)
        )

    def get_container_service_powers(
        self,
        x_amz_target: XAmzTargetGetContainerServicePowersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the list of powers that can be specified for your Amazon Lightsail container services. The power
        specifies the amount of memory, the number of vCPUs, and the base price of the container service.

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
            self._with_raw_response.get_container_service_powers(x_amz_target, request_options=request_options)
        )

    def get_container_services(
        self, x_amz_target: XAmzTargetGetContainerServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about one or more of your Amazon Lightsail container services.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_container_services(x_amz_target, request_options=request_options))

    def register_container_image(
        self,
        x_amz_target: XAmzTargetRegisterContainerImageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers a container image to your Amazon Lightsail container service. This action is not required if you
        install and use the Lightsail Control (lightsailctl) plugin to push container images to your Lightsail container
        service. For more information, see Pushing and managing container images on your Amazon Lightsail container
        services in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.register_container_image(x_amz_target, request_options=request_options))

    def update_container_service(
        self,
        x_amz_target: XAmzTargetUpdateContainerServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the configuration of your Amazon Lightsail container service, such as its power, scale, and public
        domain names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_container_service(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ContainerServicesWithRawResponse:
        return self._with_raw_response


class AsyncContainerServices:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContainerServicesWithRawResponse(client, server, auth)

    async def create_container_service(
        self,
        x_amz_target: XAmzTargetAmazonLightsailContainerServicesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Lightsail container service. A Lightsail container service is a compute resource to which
        you can deploy containers. For more information, see Container services in Amazon Lightsail in the Lightsail Dev
        Guide.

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
            await self._with_raw_response.create_container_service(x_amz_target, request_options=request_options)
        )

    async def create_container_service_deployment(
        self,
        x_amz_target: XAmzTargetCreateContainerServiceDeploymentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a deployment for your Amazon Lightsail container service. A deployment specifies the containers that
        will be launched on the container service and their settings, such as the ports to open, the environment
        variables to apply, and the launch command to run. It also specifies the container that will serve as the public
        endpoint of the deployment and its settings, such as the HTTP or HTTPS port to use, and the health check
        configuration. You can deploy containers to your container service using container images from a public registry
        such as Amazon ECR Public, or from your local machine. For more information, see Creating container images for
        your Amazon Lightsail container services in the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.create_container_service_deployment(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_container_service_registry_login(
        self,
        x_amz_target: XAmzTargetCreateContainerServiceRegistryLoginOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a temporary set of log in credentials that you can use to log in to the Docker process on your local
        machine. After you're logged in, you can use the native Docker commands to push your local container images to
        the container image registry of your Amazon Lightsail account so that you can use them with your Lightsail
        container service. The log in credentials expire 12 hours after they are created, at which point you will need
        to create a new set of log in credentials. You can only push container images to the container service registry
        of your Lightsail account. You cannot pull container images or perform any other container image management
        actions on the container service registry. After you push your container images to the container image registry
        of your Lightsail account, use the RegisterContainerImage action to register the pushed images to a specific
        Lightsail container service. This action is not required if you install and use the Lightsail Control
        (lightsailctl) plugin to push container images to your Lightsail container service. For more information, see
        Pushing and managing container images on your Amazon Lightsail container services in the Amazon Lightsail Dev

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
            await self._with_raw_response.create_container_service_registry_login(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_container_image(
        self,
        x_amz_target: XAmzTargetDeleteContainerImageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a container image that is registered to your Amazon Lightsail container service.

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
            await self._with_raw_response.delete_container_image(x_amz_target, request_options=request_options)
        )

    async def delete_container_service(
        self,
        x_amz_target: XAmzTargetDeleteContainerServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes your Amazon Lightsail container service.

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
            await self._with_raw_response.delete_container_service(x_amz_target, request_options=request_options)
        )

    async def get_container_api_metadata(
        self,
        x_amz_target: XAmzTargetGetContainerApiMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about Amazon Lightsail containers, such as the current version of the Lightsail Control
        (lightsailctl) plugin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException RegionSetupInProgressException ServiceException UnauthenticatedException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_container_api_metadata(x_amz_target, request_options=request_options)
        )

    async def get_container_images(
        self,
        x_amz_target: XAmzTargetGetContainerImagesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the container images that are registered to your Amazon Lightsail container service. If you created a
        deployment on your Lightsail container service that uses container images from a public registry like Docker
        Hub, those images are not returned as part of this action. Those images are not registered to your Lightsail
        container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_container_images(x_amz_target, request_options=request_options))

    async def get_container_log(
        self, x_amz_target: XAmzTargetGetContainerLogOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the log events of a container of your Amazon Lightsail container service. If your container service
        has more than one node (i.e., a scale greater than 1), then the log events that are returned for the specified
        container are merged from all nodes on your container service. Container logs are retained for a certain amount
        of time. For more information, see Amazon Lightsail endpoints and quotas in the Amazon Web Services General
        Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_container_log(x_amz_target, request_options=request_options))

    async def get_container_service_deployments(
        self,
        x_amz_target: XAmzTargetGetContainerServiceDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the deployments for your Amazon Lightsail container service A deployment specifies the settings, such
        as the ports and launch command, of containers that are deployed to your container service. The deployments are
        ordered by version in ascending order. The newest version is listed at the top of the response. A set number of
        deployments are kept before the oldest one is replaced with the newest one. For more information, see Amazon
        Lightsail endpoints and quotas in the Amazon Web Services General Reference.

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
            await self._with_raw_response.get_container_service_deployments(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_container_service_metric_data(
        self,
        x_amz_target: XAmzTargetGetContainerServiceMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data points of a specific metric of your Amazon Lightsail container service. Metrics report the
        utilization of your resources. Monitor and collect metric data regularly to maintain the reliability,
        availability, and performance of your resources.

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
            await self._with_raw_response.get_container_service_metric_data(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_container_service_powers(
        self,
        x_amz_target: XAmzTargetGetContainerServicePowersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the list of powers that can be specified for your Amazon Lightsail container services. The power
        specifies the amount of memory, the number of vCPUs, and the base price of the container service.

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
            await self._with_raw_response.get_container_service_powers(x_amz_target, request_options=request_options)
        )

    async def get_container_services(
        self,
        x_amz_target: XAmzTargetGetContainerServicesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about one or more of your Amazon Lightsail container services.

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
            await self._with_raw_response.get_container_services(x_amz_target, request_options=request_options)
        )

    async def register_container_image(
        self,
        x_amz_target: XAmzTargetRegisterContainerImageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers a container image to your Amazon Lightsail container service. This action is not required if you
        install and use the Lightsail Control (lightsailctl) plugin to push container images to your Lightsail container
        service. For more information, see Pushing and managing container images on your Amazon Lightsail container
        services in the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.register_container_image(x_amz_target, request_options=request_options)
        )

    async def update_container_service(
        self,
        x_amz_target: XAmzTargetUpdateContainerServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the configuration of your Amazon Lightsail container service, such as its power, scale, and public
        domain names.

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
            await self._with_raw_response.update_container_service(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncContainerServicesWithRawResponse:
        return self._with_raw_response


class ContainerServicesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_container_service(
        self,
        x_amz_target: XAmzTargetAmazonLightsailContainerServicesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerServiceErrorBody]:
        """Creates an Amazon Lightsail container service. A Lightsail container service is a compute resource to which
        you can deploy containers. For more information, see Container services in Amazon Lightsail in the Lightsail Dev
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerService"),
            headers=[
                param[XAmzTargetAmazonLightsailContainerServicesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_container_service_error_mapper,
            request_options=request_options,
        )

    def create_container_service_deployment(
        self,
        x_amz_target: XAmzTargetCreateContainerServiceDeploymentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerServiceDeploymentErrorBody]:
        """Creates a deployment for your Amazon Lightsail container service. A deployment specifies the containers that
        will be launched on the container service and their settings, such as the ports to open, the environment
        variables to apply, and the launch command to run. It also specifies the container that will serve as the public
        endpoint of the deployment and its settings, such as the HTTP or HTTPS port to use, and the health check
        configuration. You can deploy containers to your container service using container images from a public registry
        such as Amazon ECR Public, or from your local machine. For more information, see Creating container images for
        your Amazon Lightsail container services in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerServiceDeployment"),
            headers=[
                param[XAmzTargetCreateContainerServiceDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_container_service_deployment_error_mapper,
            request_options=request_options,
        )

    def create_container_service_registry_login(
        self,
        x_amz_target: XAmzTargetCreateContainerServiceRegistryLoginOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerServiceRegistryLoginErrorBody]:
        """Creates a temporary set of log in credentials that you can use to log in to the Docker process on your local
        machine. After you're logged in, you can use the native Docker commands to push your local container images to
        the container image registry of your Amazon Lightsail account so that you can use them with your Lightsail
        container service. The log in credentials expire 12 hours after they are created, at which point you will need
        to create a new set of log in credentials. You can only push container images to the container service registry
        of your Lightsail account. You cannot pull container images or perform any other container image management
        actions on the container service registry. After you push your container images to the container image registry
        of your Lightsail account, use the RegisterContainerImage action to register the pushed images to a specific
        Lightsail container service. This action is not required if you install and use the Lightsail Control
        (lightsailctl) plugin to push container images to your Lightsail container service. For more information, see
        Pushing and managing container images on your Amazon Lightsail container services in the Amazon Lightsail Dev

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerServiceRegistryLogin"),
            headers=[
                param[XAmzTargetCreateContainerServiceRegistryLoginOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_container_service_registry_login_error_mapper,
            request_options=request_options,
        )

    def delete_container_image(
        self, x_amz_target: XAmzTargetDeleteContainerImageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteContainerImageErrorBody]:
        """Deletes a container image that is registered to your Amazon Lightsail container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerImage"),
            headers=[
                param[XAmzTargetDeleteContainerImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_container_image_error_mapper,
            request_options=request_options,
        )

    def delete_container_service(
        self,
        x_amz_target: XAmzTargetDeleteContainerServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContainerServiceErrorBody]:
        """Deletes your Amazon Lightsail container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerService"),
            headers=[
                param[XAmzTargetDeleteContainerServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_container_service_error_mapper,
            request_options=request_options,
        )

    def get_container_api_metadata(
        self,
        x_amz_target: XAmzTargetGetContainerApiMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerApiMetadataErrorBody]:
        """Returns information about Amazon Lightsail containers, such as the current version of the Lightsail Control
        (lightsailctl) plugin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerAPIMetadata"),
            headers=[
                param[XAmzTargetGetContainerApiMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_container_api_metadata_error_mapper,
            request_options=request_options,
        )

    def get_container_images(
        self, x_amz_target: XAmzTargetGetContainerImagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContainerImagesErrorBody]:
        """Returns the container images that are registered to your Amazon Lightsail container service. If you created a
        deployment on your Lightsail container service that uses container images from a public registry like Docker
        Hub, those images are not returned as part of this action. Those images are not registered to your Lightsail
        container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerImages"),
            headers=[
                param[XAmzTargetGetContainerImagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_container_images_error_mapper,
            request_options=request_options,
        )

    def get_container_log(
        self, x_amz_target: XAmzTargetGetContainerLogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContainerLogErrorBody]:
        """Returns the log events of a container of your Amazon Lightsail container service. If your container service
        has more than one node (i.e., a scale greater than 1), then the log events that are returned for the specified
        container are merged from all nodes on your container service. Container logs are retained for a certain amount
        of time. For more information, see Amazon Lightsail endpoints and quotas in the Amazon Web Services General
        Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerLog"),
            headers=[
                param[XAmzTargetGetContainerLogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_container_log_error_mapper,
            request_options=request_options,
        )

    def get_container_service_deployments(
        self,
        x_amz_target: XAmzTargetGetContainerServiceDeploymentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerServiceDeploymentsErrorBody]:
        """Returns the deployments for your Amazon Lightsail container service A deployment specifies the settings, such
        as the ports and launch command, of containers that are deployed to your container service. The deployments are
        ordered by version in ascending order. The newest version is listed at the top of the response. A set number of
        deployments are kept before the oldest one is replaced with the newest one. For more information, see Amazon
        Lightsail endpoints and quotas in the Amazon Web Services General Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerServiceDeployments"),
            headers=[
                param[XAmzTargetGetContainerServiceDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_container_service_deployments_error_mapper,
            request_options=request_options,
        )

    def get_container_service_metric_data(
        self,
        x_amz_target: XAmzTargetGetContainerServiceMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerServiceMetricDataErrorBody]:
        """Returns the data points of a specific metric of your Amazon Lightsail container service. Metrics report the
        utilization of your resources. Monitor and collect metric data regularly to maintain the reliability,
        availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerServiceMetricData"),
            headers=[
                param[XAmzTargetGetContainerServiceMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_container_service_metric_data_error_mapper,
            request_options=request_options,
        )

    def get_container_service_powers(
        self,
        x_amz_target: XAmzTargetGetContainerServicePowersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerServicePowersErrorBody]:
        """Returns the list of powers that can be specified for your Amazon Lightsail container services. The power
        specifies the amount of memory, the number of vCPUs, and the base price of the container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerServicePowers"),
            headers=[
                param[XAmzTargetGetContainerServicePowersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_container_service_powers_error_mapper,
            request_options=request_options,
        )

    def get_container_services(
        self, x_amz_target: XAmzTargetGetContainerServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContainerServicesErrorBody]:
        """Returns information about one or more of your Amazon Lightsail container services.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerServices"),
            headers=[
                param[XAmzTargetGetContainerServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_container_services_error_mapper,
            request_options=request_options,
        )

    def register_container_image(
        self,
        x_amz_target: XAmzTargetRegisterContainerImageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterContainerImageErrorBody]:
        """Registers a container image to your Amazon Lightsail container service. This action is not required if you
        install and use the Lightsail Control (lightsailctl) plugin to push container images to your Lightsail container
        service. For more information, see Pushing and managing container images on your Amazon Lightsail container
        services in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterContainerImage"),
            headers=[
                param[XAmzTargetRegisterContainerImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_container_image_error_mapper,
            request_options=request_options,
        )

    def update_container_service(
        self,
        x_amz_target: XAmzTargetUpdateContainerServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerServiceErrorBody]:
        """Updates the configuration of your Amazon Lightsail container service, such as its power, scale, and public
        domain names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerService"),
            headers=[
                param[XAmzTargetUpdateContainerServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_container_service_error_mapper,
            request_options=request_options,
        )


class AsyncContainerServicesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_container_service(
        self,
        x_amz_target: XAmzTargetAmazonLightsailContainerServicesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerServiceErrorBody]:
        """Creates an Amazon Lightsail container service. A Lightsail container service is a compute resource to which
        you can deploy containers. For more information, see Container services in Amazon Lightsail in the Lightsail Dev
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerService"),
            headers=[
                param[XAmzTargetAmazonLightsailContainerServicesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_container_service_error_mapper,
            request_options=request_options,
        )

    async def create_container_service_deployment(
        self,
        x_amz_target: XAmzTargetCreateContainerServiceDeploymentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerServiceDeploymentErrorBody]:
        """Creates a deployment for your Amazon Lightsail container service. A deployment specifies the containers that
        will be launched on the container service and their settings, such as the ports to open, the environment
        variables to apply, and the launch command to run. It also specifies the container that will serve as the public
        endpoint of the deployment and its settings, such as the HTTP or HTTPS port to use, and the health check
        configuration. You can deploy containers to your container service using container images from a public registry
        such as Amazon ECR Public, or from your local machine. For more information, see Creating container images for
        your Amazon Lightsail container services in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerServiceDeployment"),
            headers=[
                param[XAmzTargetCreateContainerServiceDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_container_service_deployment_error_mapper,
            request_options=request_options,
        )

    async def create_container_service_registry_login(
        self,
        x_amz_target: XAmzTargetCreateContainerServiceRegistryLoginOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerServiceRegistryLoginErrorBody]:
        """Creates a temporary set of log in credentials that you can use to log in to the Docker process on your local
        machine. After you're logged in, you can use the native Docker commands to push your local container images to
        the container image registry of your Amazon Lightsail account so that you can use them with your Lightsail
        container service. The log in credentials expire 12 hours after they are created, at which point you will need
        to create a new set of log in credentials. You can only push container images to the container service registry
        of your Lightsail account. You cannot pull container images or perform any other container image management
        actions on the container service registry. After you push your container images to the container image registry
        of your Lightsail account, use the RegisterContainerImage action to register the pushed images to a specific
        Lightsail container service. This action is not required if you install and use the Lightsail Control
        (lightsailctl) plugin to push container images to your Lightsail container service. For more information, see
        Pushing and managing container images on your Amazon Lightsail container services in the Amazon Lightsail Dev

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerServiceRegistryLogin"),
            headers=[
                param[XAmzTargetCreateContainerServiceRegistryLoginOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_container_service_registry_login_error_mapper,
            request_options=request_options,
        )

    async def delete_container_image(
        self,
        x_amz_target: XAmzTargetDeleteContainerImageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContainerImageErrorBody]:
        """Deletes a container image that is registered to your Amazon Lightsail container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerImage"),
            headers=[
                param[XAmzTargetDeleteContainerImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_container_image_error_mapper,
            request_options=request_options,
        )

    async def delete_container_service(
        self,
        x_amz_target: XAmzTargetDeleteContainerServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContainerServiceErrorBody]:
        """Deletes your Amazon Lightsail container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerService"),
            headers=[
                param[XAmzTargetDeleteContainerServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_container_service_error_mapper,
            request_options=request_options,
        )

    async def get_container_api_metadata(
        self,
        x_amz_target: XAmzTargetGetContainerApiMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerApiMetadataErrorBody]:
        """Returns information about Amazon Lightsail containers, such as the current version of the Lightsail Control
        (lightsailctl) plugin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerAPIMetadata"),
            headers=[
                param[XAmzTargetGetContainerApiMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_container_api_metadata_error_mapper,
            request_options=request_options,
        )

    async def get_container_images(
        self,
        x_amz_target: XAmzTargetGetContainerImagesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerImagesErrorBody]:
        """Returns the container images that are registered to your Amazon Lightsail container service. If you created a
        deployment on your Lightsail container service that uses container images from a public registry like Docker
        Hub, those images are not returned as part of this action. Those images are not registered to your Lightsail
        container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerImages"),
            headers=[
                param[XAmzTargetGetContainerImagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_container_images_error_mapper,
            request_options=request_options,
        )

    async def get_container_log(
        self, x_amz_target: XAmzTargetGetContainerLogOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContainerLogErrorBody]:
        """Returns the log events of a container of your Amazon Lightsail container service. If your container service
        has more than one node (i.e., a scale greater than 1), then the log events that are returned for the specified
        container are merged from all nodes on your container service. Container logs are retained for a certain amount
        of time. For more information, see Amazon Lightsail endpoints and quotas in the Amazon Web Services General
        Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerLog"),
            headers=[
                param[XAmzTargetGetContainerLogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_container_log_error_mapper,
            request_options=request_options,
        )

    async def get_container_service_deployments(
        self,
        x_amz_target: XAmzTargetGetContainerServiceDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerServiceDeploymentsErrorBody]:
        """Returns the deployments for your Amazon Lightsail container service A deployment specifies the settings, such
        as the ports and launch command, of containers that are deployed to your container service. The deployments are
        ordered by version in ascending order. The newest version is listed at the top of the response. A set number of
        deployments are kept before the oldest one is replaced with the newest one. For more information, see Amazon
        Lightsail endpoints and quotas in the Amazon Web Services General Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerServiceDeployments"),
            headers=[
                param[XAmzTargetGetContainerServiceDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_container_service_deployments_error_mapper,
            request_options=request_options,
        )

    async def get_container_service_metric_data(
        self,
        x_amz_target: XAmzTargetGetContainerServiceMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerServiceMetricDataErrorBody]:
        """Returns the data points of a specific metric of your Amazon Lightsail container service. Metrics report the
        utilization of your resources. Monitor and collect metric data regularly to maintain the reliability,
        availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerServiceMetricData"),
            headers=[
                param[XAmzTargetGetContainerServiceMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_container_service_metric_data_error_mapper,
            request_options=request_options,
        )

    async def get_container_service_powers(
        self,
        x_amz_target: XAmzTargetGetContainerServicePowersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerServicePowersErrorBody]:
        """Returns the list of powers that can be specified for your Amazon Lightsail container services. The power
        specifies the amount of memory, the number of vCPUs, and the base price of the container service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerServicePowers"),
            headers=[
                param[XAmzTargetGetContainerServicePowersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_container_service_powers_error_mapper,
            request_options=request_options,
        )

    async def get_container_services(
        self,
        x_amz_target: XAmzTargetGetContainerServicesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContainerServicesErrorBody]:
        """Returns information about one or more of your Amazon Lightsail container services.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContainerServices"),
            headers=[
                param[XAmzTargetGetContainerServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_container_services_error_mapper,
            request_options=request_options,
        )

    async def register_container_image(
        self,
        x_amz_target: XAmzTargetRegisterContainerImageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterContainerImageErrorBody]:
        """Registers a container image to your Amazon Lightsail container service. This action is not required if you
        install and use the Lightsail Control (lightsailctl) plugin to push container images to your Lightsail container
        service. For more information, see Pushing and managing container images on your Amazon Lightsail container
        services in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterContainerImage"),
            headers=[
                param[XAmzTargetRegisterContainerImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_container_image_error_mapper,
            request_options=request_options,
        )

    async def update_container_service(
        self,
        x_amz_target: XAmzTargetUpdateContainerServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerServiceErrorBody]:
        """Updates the configuration of your Amazon Lightsail container service, such as its power, scale, and public
        domain names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerService"),
            headers=[
                param[XAmzTargetUpdateContainerServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_container_service_error_mapper,
            request_options=request_options,
        )
