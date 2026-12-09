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
from ..errors.create_bucket_access_key_error import (
    CreateBucketAccessKeyErrorBody,
    create_bucket_access_key_error_mapper,
)
from ..errors.create_bucket_error import CreateBucketErrorBody, create_bucket_error_mapper
from ..errors.delete_bucket_access_key_error import (
    DeleteBucketAccessKeyErrorBody,
    delete_bucket_access_key_error_mapper,
)
from ..errors.delete_bucket_error import DeleteBucketErrorBody, delete_bucket_error_mapper
from ..errors.get_bucket_access_keys_error import GetBucketAccessKeysErrorBody, get_bucket_access_keys_error_mapper
from ..errors.get_bucket_bundles_error import GetBucketBundlesErrorBody, get_bucket_bundles_error_mapper
from ..errors.get_bucket_metric_data_error import GetBucketMetricDataErrorBody, get_bucket_metric_data_error_mapper
from ..errors.get_buckets_error import GetBucketsErrorBody, get_buckets_error_mapper
from ..errors.set_resource_access_for_bucket_error import (
    SetResourceAccessForBucketErrorBody,
    set_resource_access_for_bucket_error_mapper,
)
from ..errors.update_bucket_bundle_error import UpdateBucketBundleErrorBody, update_bucket_bundle_error_mapper
from ..errors.update_bucket_error import UpdateBucketErrorBody, update_bucket_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_buckets_api import XAmzTargetAmazonLightsailBucketsApiOrStr
from ..models.enums.x_amz_target_create_bucket_access_key import XAmzTargetCreateBucketAccessKeyOrStr
from ..models.enums.x_amz_target_delete_bucket import XAmzTargetDeleteBucketOrStr
from ..models.enums.x_amz_target_delete_bucket_access_key import XAmzTargetDeleteBucketAccessKeyOrStr
from ..models.enums.x_amz_target_get_bucket_access_keys import XAmzTargetGetBucketAccessKeysOrStr
from ..models.enums.x_amz_target_get_bucket_bundles import XAmzTargetGetBucketBundlesOrStr
from ..models.enums.x_amz_target_get_bucket_metric_data import XAmzTargetGetBucketMetricDataOrStr
from ..models.enums.x_amz_target_get_buckets import XAmzTargetGetBucketsOrStr
from ..models.enums.x_amz_target_set_resource_access_for_bucket import XAmzTargetSetResourceAccessForBucketOrStr
from ..models.enums.x_amz_target_update_bucket import XAmzTargetUpdateBucketOrStr
from ..models.enums.x_amz_target_update_bucket_bundle import XAmzTargetUpdateBucketBundleOrStr
from ..server.server import Server


class Buckets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BucketsWithRawResponse(client, server, auth)

    def create_bucket(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBucketsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Lightsail bucket. A bucket is a cloud storage resource available in the Lightsail object
        storage service. Use buckets to store objects such as data and its descriptive metadata. For more information
        about buckets, see Buckets in Amazon Lightsail in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException RegionSetupInProgressException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_bucket(x_amz_target, request_options=request_options))

    def create_bucket_access_key(
        self, x_amz_target: XAmzTargetCreateBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new access key for the specified Amazon Lightsail bucket. Access keys consist of an access key ID
        and corresponding secret access key. Access keys grant full programmatic access to the specified bucket and its
        objects. You can have a maximum of two access keys per bucket. Use the GetBucketAccessKeys action to get a list
        of current access keys for a specific bucket. For more information about access keys, see Creating access keys
        for a bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide. The secretAccessKey value is returned
        only in response to the CreateBucketAccessKey action. You can get a secret access key only when you first create
        an access key; you cannot get the secret access key later. If you lose the secret access key, you must create a
        new access key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_bucket_access_key(x_amz_target, request_options=request_options))

    def delete_bucket(
        self, x_amz_target: XAmzTargetDeleteBucketOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a Amazon Lightsail bucket. When you delete your bucket, the bucket name is released and can be reused
        for a new bucket in your account or another Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_bucket(x_amz_target, request_options=request_options))

    def delete_bucket_access_key(
        self, x_amz_target: XAmzTargetDeleteBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an access key for the specified Amazon Lightsail bucket. We recommend that you delete an access key
        if the secret access key is compromised. For more information about access keys, see Creating access keys for a
        bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_bucket_access_key(x_amz_target, request_options=request_options))

    def get_bucket_access_keys(
        self, x_amz_target: XAmzTargetGetBucketAccessKeysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the existing access key IDs for the specified Amazon Lightsail bucket. This action does not return
        the secret access key value of an access key. You can get a secret access key only when you create it from the
        response of the CreateBucketAccessKey action. If you lose the secret access key, you must create a new access
        key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_bucket_access_keys(x_amz_target, request_options=request_options))

    def get_bucket_bundles(
        self, x_amz_target: XAmzTargetGetBucketBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the bundles that you can apply to a Amazon Lightsail bucket. The bucket bundle specifies the monthly
        cost, storage quota, and data transfer quota for a bucket. Use the UpdateBucketBundle action to update the
        bundle for a bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException RegionSetupInProgressException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_bucket_bundles(x_amz_target, request_options=request_options))

    def get_bucket_metric_data(
        self, x_amz_target: XAmzTargetGetBucketMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the data points of a specific metric for an Amazon Lightsail bucket. Metrics report the utilization
        of a bucket. View and collect metric data regularly to monitor the number of objects stored in a bucket
        (including object versions) and the storage space used by those objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_bucket_metric_data(x_amz_target, request_options=request_options))

    def get_buckets(
        self, x_amz_target: XAmzTargetGetBucketsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about one or more Amazon Lightsail buckets. The information returned includes the
        synchronization status of the Amazon Simple Storage Service (Amazon S3) account-level block public access
        feature for your Lightsail buckets. For more information about buckets, see Buckets in Amazon Lightsail in the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_buckets(x_amz_target, request_options=request_options))

    def set_resource_access_for_bucket(
        self,
        x_amz_target: XAmzTargetSetResourceAccessForBucketOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the Amazon Lightsail resources that can access the specified Lightsail bucket. Lightsail buckets
        currently support setting access for Lightsail instances in the same Amazon Web Services Region.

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
            self._with_raw_response.set_resource_access_for_bucket(x_amz_target, request_options=request_options)
        )

    def update_bucket(
        self, x_amz_target: XAmzTargetUpdateBucketOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing Amazon Lightsail bucket. Use this action to update the configuration of an existing
        bucket, such as versioning, public accessibility, and the Amazon Web Services accounts that can access the
        bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_bucket(x_amz_target, request_options=request_options))

    def update_bucket_bundle(
        self, x_amz_target: XAmzTargetUpdateBucketBundleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the bundle, or storage plan, of an existing Amazon Lightsail bucket. A bucket bundle specifies the
        monthly cost, storage space, and data transfer quota for a bucket. You can update a bucket's bundle only one
        time within a monthly Amazon Web Services billing cycle. To determine if you can update a bucket's bundle, use
        the GetBuckets action. The ableToUpdateBundle parameter in the response will indicate whether you can currently
        update a bucket's bundle. Update a bucket's bundle if it's consistently going over its storage space or data
        transfer quota, or if a bucket's usage is consistently in the lower range of its storage space or data transfer
        quota. Due to the unpredictable usage fluctuations that a bucket might experience, we strongly recommend that
        you update a bucket's bundle only as a long-term strategy, instead of as a short-term, monthly cost-cutting
        measure. Choose a bucket bundle that will provide the bucket with ample storage space and data transfer for a
        long time to come.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_bucket_bundle(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BucketsWithRawResponse:
        return self._with_raw_response


class AsyncBuckets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBucketsWithRawResponse(client, server, auth)

    async def create_bucket(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBucketsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Lightsail bucket. A bucket is a cloud storage resource available in the Lightsail object
        storage service. Use buckets to store objects such as data and its descriptive metadata. For more information
        about buckets, see Buckets in Amazon Lightsail in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException RegionSetupInProgressException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_bucket(x_amz_target, request_options=request_options))

    async def create_bucket_access_key(
        self,
        x_amz_target: XAmzTargetCreateBucketAccessKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new access key for the specified Amazon Lightsail bucket. Access keys consist of an access key ID
        and corresponding secret access key. Access keys grant full programmatic access to the specified bucket and its
        objects. You can have a maximum of two access keys per bucket. Use the GetBucketAccessKeys action to get a list
        of current access keys for a specific bucket. For more information about access keys, see Creating access keys
        for a bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide. The secretAccessKey value is returned
        only in response to the CreateBucketAccessKey action. You can get a secret access key only when you first create
        an access key; you cannot get the secret access key later. If you lose the secret access key, you must create a
        new access key.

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
            await self._with_raw_response.create_bucket_access_key(x_amz_target, request_options=request_options)
        )

    async def delete_bucket(
        self, x_amz_target: XAmzTargetDeleteBucketOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a Amazon Lightsail bucket. When you delete your bucket, the bucket name is released and can be reused
        for a new bucket in your account or another Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_bucket(x_amz_target, request_options=request_options))

    async def delete_bucket_access_key(
        self,
        x_amz_target: XAmzTargetDeleteBucketAccessKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an access key for the specified Amazon Lightsail bucket. We recommend that you delete an access key
        if the secret access key is compromised. For more information about access keys, see Creating access keys for a
        bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide.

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
            await self._with_raw_response.delete_bucket_access_key(x_amz_target, request_options=request_options)
        )

    async def get_bucket_access_keys(
        self,
        x_amz_target: XAmzTargetGetBucketAccessKeysOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the existing access key IDs for the specified Amazon Lightsail bucket. This action does not return
        the secret access key value of an access key. You can get a secret access key only when you create it from the
        response of the CreateBucketAccessKey action. If you lose the secret access key, you must create a new access
        key.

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
            await self._with_raw_response.get_bucket_access_keys(x_amz_target, request_options=request_options)
        )

    async def get_bucket_bundles(
        self, x_amz_target: XAmzTargetGetBucketBundlesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the bundles that you can apply to a Amazon Lightsail bucket. The bucket bundle specifies the monthly
        cost, storage quota, and data transfer quota for a bucket. Use the UpdateBucketBundle action to update the
        bundle for a bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException RegionSetupInProgressException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_bucket_bundles(x_amz_target, request_options=request_options))

    async def get_bucket_metric_data(
        self,
        x_amz_target: XAmzTargetGetBucketMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data points of a specific metric for an Amazon Lightsail bucket. Metrics report the utilization
        of a bucket. View and collect metric data regularly to monitor the number of objects stored in a bucket
        (including object versions) and the storage space used by those objects.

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
            await self._with_raw_response.get_bucket_metric_data(x_amz_target, request_options=request_options)
        )

    async def get_buckets(
        self, x_amz_target: XAmzTargetGetBucketsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about one or more Amazon Lightsail buckets. The information returned includes the
        synchronization status of the Amazon Simple Storage Service (Amazon S3) account-level block public access
        feature for your Lightsail buckets. For more information about buckets, see Buckets in Amazon Lightsail in the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_buckets(x_amz_target, request_options=request_options))

    async def set_resource_access_for_bucket(
        self,
        x_amz_target: XAmzTargetSetResourceAccessForBucketOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the Amazon Lightsail resources that can access the specified Lightsail bucket. Lightsail buckets
        currently support setting access for Lightsail instances in the same Amazon Web Services Region.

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
            await self._with_raw_response.set_resource_access_for_bucket(x_amz_target, request_options=request_options)
        )

    async def update_bucket(
        self, x_amz_target: XAmzTargetUpdateBucketOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing Amazon Lightsail bucket. Use this action to update the configuration of an existing
        bucket, such as versioning, public accessibility, and the Amazon Web Services accounts that can access the
        bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_bucket(x_amz_target, request_options=request_options))

    async def update_bucket_bundle(
        self,
        x_amz_target: XAmzTargetUpdateBucketBundleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the bundle, or storage plan, of an existing Amazon Lightsail bucket. A bucket bundle specifies the
        monthly cost, storage space, and data transfer quota for a bucket. You can update a bucket's bundle only one
        time within a monthly Amazon Web Services billing cycle. To determine if you can update a bucket's bundle, use
        the GetBuckets action. The ableToUpdateBundle parameter in the response will indicate whether you can currently
        update a bucket's bundle. Update a bucket's bundle if it's consistently going over its storage space or data
        transfer quota, or if a bucket's usage is consistently in the lower range of its storage space or data transfer
        quota. Due to the unpredictable usage fluctuations that a bucket might experience, we strongly recommend that
        you update a bucket's bundle only as a long-term strategy, instead of as a short-term, monthly cost-cutting
        measure. Choose a bucket bundle that will provide the bucket with ample storage space and data transfer for a
        long time to come.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException NotFoundException RegionSetupInProgressException
                ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_bucket_bundle(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBucketsWithRawResponse:
        return self._with_raw_response


class BucketsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_bucket(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBucketsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBucketErrorBody]:
        """Creates an Amazon Lightsail bucket. A bucket is a cloud storage resource available in the Lightsail object
        storage service. Use buckets to store objects such as data and its descriptive metadata. For more information
        about buckets, see Buckets in Amazon Lightsail in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBucket"),
            headers=[
                param[XAmzTargetAmazonLightsailBucketsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_bucket_error_mapper,
            request_options=request_options,
        )

    def create_bucket_access_key(
        self, x_amz_target: XAmzTargetCreateBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateBucketAccessKeyErrorBody]:
        """Creates a new access key for the specified Amazon Lightsail bucket. Access keys consist of an access key ID
        and corresponding secret access key. Access keys grant full programmatic access to the specified bucket and its
        objects. You can have a maximum of two access keys per bucket. Use the GetBucketAccessKeys action to get a list
        of current access keys for a specific bucket. For more information about access keys, see Creating access keys
        for a bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide. The secretAccessKey value is returned
        only in response to the CreateBucketAccessKey action. You can get a secret access key only when you first create
        an access key; you cannot get the secret access key later. If you lose the secret access key, you must create a
        new access key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBucketAccessKey"),
            headers=[
                param[XAmzTargetCreateBucketAccessKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_bucket_access_key_error_mapper,
            request_options=request_options,
        )

    def delete_bucket(
        self, x_amz_target: XAmzTargetDeleteBucketOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBucketErrorBody]:
        """Deletes a Amazon Lightsail bucket. When you delete your bucket, the bucket name is released and can be reused
        for a new bucket in your account or another Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBucket"),
            headers=[
                param[XAmzTargetDeleteBucketOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_bucket_error_mapper,
            request_options=request_options,
        )

    def delete_bucket_access_key(
        self, x_amz_target: XAmzTargetDeleteBucketAccessKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBucketAccessKeyErrorBody]:
        """Deletes an access key for the specified Amazon Lightsail bucket. We recommend that you delete an access key
        if the secret access key is compromised. For more information about access keys, see Creating access keys for a
        bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBucketAccessKey"),
            headers=[
                param[XAmzTargetDeleteBucketAccessKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_bucket_access_key_error_mapper,
            request_options=request_options,
        )

    def get_bucket_access_keys(
        self, x_amz_target: XAmzTargetGetBucketAccessKeysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBucketAccessKeysErrorBody]:
        """Returns the existing access key IDs for the specified Amazon Lightsail bucket. This action does not return
        the secret access key value of an access key. You can get a secret access key only when you create it from the
        response of the CreateBucketAccessKey action. If you lose the secret access key, you must create a new access
        key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBucketAccessKeys"),
            headers=[
                param[XAmzTargetGetBucketAccessKeysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_bucket_access_keys_error_mapper,
            request_options=request_options,
        )

    def get_bucket_bundles(
        self, x_amz_target: XAmzTargetGetBucketBundlesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBucketBundlesErrorBody]:
        """Returns the bundles that you can apply to a Amazon Lightsail bucket. The bucket bundle specifies the monthly
        cost, storage quota, and data transfer quota for a bucket. Use the UpdateBucketBundle action to update the
        bundle for a bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBucketBundles"),
            headers=[
                param[XAmzTargetGetBucketBundlesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_bucket_bundles_error_mapper,
            request_options=request_options,
        )

    def get_bucket_metric_data(
        self, x_amz_target: XAmzTargetGetBucketMetricDataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBucketMetricDataErrorBody]:
        """Returns the data points of a specific metric for an Amazon Lightsail bucket. Metrics report the utilization
        of a bucket. View and collect metric data regularly to monitor the number of objects stored in a bucket
        (including object versions) and the storage space used by those objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBucketMetricData"),
            headers=[
                param[XAmzTargetGetBucketMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_bucket_metric_data_error_mapper,
            request_options=request_options,
        )

    def get_buckets(
        self, x_amz_target: XAmzTargetGetBucketsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBucketsErrorBody]:
        """Returns information about one or more Amazon Lightsail buckets. The information returned includes the
        synchronization status of the Amazon Simple Storage Service (Amazon S3) account-level block public access
        feature for your Lightsail buckets. For more information about buckets, see Buckets in Amazon Lightsail in the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBuckets"),
            headers=[
                param[XAmzTargetGetBucketsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_buckets_error_mapper,
            request_options=request_options,
        )

    def set_resource_access_for_bucket(
        self,
        x_amz_target: XAmzTargetSetResourceAccessForBucketOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetResourceAccessForBucketErrorBody]:
        """Sets the Amazon Lightsail resources that can access the specified Lightsail bucket. Lightsail buckets
        currently support setting access for Lightsail instances in the same Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetResourceAccessForBucket"),
            headers=[
                param[XAmzTargetSetResourceAccessForBucketOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_resource_access_for_bucket_error_mapper,
            request_options=request_options,
        )

    def update_bucket(
        self, x_amz_target: XAmzTargetUpdateBucketOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateBucketErrorBody]:
        """Updates an existing Amazon Lightsail bucket. Use this action to update the configuration of an existing
        bucket, such as versioning, public accessibility, and the Amazon Web Services accounts that can access the
        bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateBucket"),
            headers=[
                param[XAmzTargetUpdateBucketOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_bucket_error_mapper,
            request_options=request_options,
        )

    def update_bucket_bundle(
        self, x_amz_target: XAmzTargetUpdateBucketBundleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateBucketBundleErrorBody]:
        """Updates the bundle, or storage plan, of an existing Amazon Lightsail bucket. A bucket bundle specifies the
        monthly cost, storage space, and data transfer quota for a bucket. You can update a bucket's bundle only one
        time within a monthly Amazon Web Services billing cycle. To determine if you can update a bucket's bundle, use
        the GetBuckets action. The ableToUpdateBundle parameter in the response will indicate whether you can currently
        update a bucket's bundle. Update a bucket's bundle if it's consistently going over its storage space or data
        transfer quota, or if a bucket's usage is consistently in the lower range of its storage space or data transfer
        quota. Due to the unpredictable usage fluctuations that a bucket might experience, we strongly recommend that
        you update a bucket's bundle only as a long-term strategy, instead of as a short-term, monthly cost-cutting
        measure. Choose a bucket bundle that will provide the bucket with ample storage space and data transfer for a
        long time to come.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateBucketBundle"),
            headers=[
                param[XAmzTargetUpdateBucketBundleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_bucket_bundle_error_mapper,
            request_options=request_options,
        )


class AsyncBucketsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_bucket(
        self,
        x_amz_target: XAmzTargetAmazonLightsailBucketsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBucketErrorBody]:
        """Creates an Amazon Lightsail bucket. A bucket is a cloud storage resource available in the Lightsail object
        storage service. Use buckets to store objects such as data and its descriptive metadata. For more information
        about buckets, see Buckets in Amazon Lightsail in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBucket"),
            headers=[
                param[XAmzTargetAmazonLightsailBucketsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_bucket_error_mapper,
            request_options=request_options,
        )

    async def create_bucket_access_key(
        self,
        x_amz_target: XAmzTargetCreateBucketAccessKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBucketAccessKeyErrorBody]:
        """Creates a new access key for the specified Amazon Lightsail bucket. Access keys consist of an access key ID
        and corresponding secret access key. Access keys grant full programmatic access to the specified bucket and its
        objects. You can have a maximum of two access keys per bucket. Use the GetBucketAccessKeys action to get a list
        of current access keys for a specific bucket. For more information about access keys, see Creating access keys
        for a bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide. The secretAccessKey value is returned
        only in response to the CreateBucketAccessKey action. You can get a secret access key only when you first create
        an access key; you cannot get the secret access key later. If you lose the secret access key, you must create a
        new access key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBucketAccessKey"),
            headers=[
                param[XAmzTargetCreateBucketAccessKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_bucket_access_key_error_mapper,
            request_options=request_options,
        )

    async def delete_bucket(
        self, x_amz_target: XAmzTargetDeleteBucketOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBucketErrorBody]:
        """Deletes a Amazon Lightsail bucket. When you delete your bucket, the bucket name is released and can be reused
        for a new bucket in your account or another Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBucket"),
            headers=[
                param[XAmzTargetDeleteBucketOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_bucket_error_mapper,
            request_options=request_options,
        )

    async def delete_bucket_access_key(
        self,
        x_amz_target: XAmzTargetDeleteBucketAccessKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteBucketAccessKeyErrorBody]:
        """Deletes an access key for the specified Amazon Lightsail bucket. We recommend that you delete an access key
        if the secret access key is compromised. For more information about access keys, see Creating access keys for a
        bucket in Amazon Lightsail in the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBucketAccessKey"),
            headers=[
                param[XAmzTargetDeleteBucketAccessKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_bucket_access_key_error_mapper,
            request_options=request_options,
        )

    async def get_bucket_access_keys(
        self,
        x_amz_target: XAmzTargetGetBucketAccessKeysOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBucketAccessKeysErrorBody]:
        """Returns the existing access key IDs for the specified Amazon Lightsail bucket. This action does not return
        the secret access key value of an access key. You can get a secret access key only when you create it from the
        response of the CreateBucketAccessKey action. If you lose the secret access key, you must create a new access
        key.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBucketAccessKeys"),
            headers=[
                param[XAmzTargetGetBucketAccessKeysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_bucket_access_keys_error_mapper,
            request_options=request_options,
        )

    async def get_bucket_bundles(
        self, x_amz_target: XAmzTargetGetBucketBundlesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBucketBundlesErrorBody]:
        """Returns the bundles that you can apply to a Amazon Lightsail bucket. The bucket bundle specifies the monthly
        cost, storage quota, and data transfer quota for a bucket. Use the UpdateBucketBundle action to update the
        bundle for a bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBucketBundles"),
            headers=[
                param[XAmzTargetGetBucketBundlesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_bucket_bundles_error_mapper,
            request_options=request_options,
        )

    async def get_bucket_metric_data(
        self,
        x_amz_target: XAmzTargetGetBucketMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBucketMetricDataErrorBody]:
        """Returns the data points of a specific metric for an Amazon Lightsail bucket. Metrics report the utilization
        of a bucket. View and collect metric data regularly to monitor the number of objects stored in a bucket
        (including object versions) and the storage space used by those objects.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBucketMetricData"),
            headers=[
                param[XAmzTargetGetBucketMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_bucket_metric_data_error_mapper,
            request_options=request_options,
        )

    async def get_buckets(
        self, x_amz_target: XAmzTargetGetBucketsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBucketsErrorBody]:
        """Returns information about one or more Amazon Lightsail buckets. The information returned includes the
        synchronization status of the Amazon Simple Storage Service (Amazon S3) account-level block public access
        feature for your Lightsail buckets. For more information about buckets, see Buckets in Amazon Lightsail in the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBuckets"),
            headers=[
                param[XAmzTargetGetBucketsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_buckets_error_mapper,
            request_options=request_options,
        )

    async def set_resource_access_for_bucket(
        self,
        x_amz_target: XAmzTargetSetResourceAccessForBucketOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetResourceAccessForBucketErrorBody]:
        """Sets the Amazon Lightsail resources that can access the specified Lightsail bucket. Lightsail buckets
        currently support setting access for Lightsail instances in the same Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetResourceAccessForBucket"),
            headers=[
                param[XAmzTargetSetResourceAccessForBucketOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_resource_access_for_bucket_error_mapper,
            request_options=request_options,
        )

    async def update_bucket(
        self, x_amz_target: XAmzTargetUpdateBucketOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateBucketErrorBody]:
        """Updates an existing Amazon Lightsail bucket. Use this action to update the configuration of an existing
        bucket, such as versioning, public accessibility, and the Amazon Web Services accounts that can access the
        bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateBucket"),
            headers=[
                param[XAmzTargetUpdateBucketOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_bucket_error_mapper,
            request_options=request_options,
        )

    async def update_bucket_bundle(
        self,
        x_amz_target: XAmzTargetUpdateBucketBundleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateBucketBundleErrorBody]:
        """Updates the bundle, or storage plan, of an existing Amazon Lightsail bucket. A bucket bundle specifies the
        monthly cost, storage space, and data transfer quota for a bucket. You can update a bucket's bundle only one
        time within a monthly Amazon Web Services billing cycle. To determine if you can update a bucket's bundle, use
        the GetBuckets action. The ableToUpdateBundle parameter in the response will indicate whether you can currently
        update a bucket's bundle. Update a bucket's bundle if it's consistently going over its storage space or data
        transfer quota, or if a bucket's usage is consistently in the lower range of its storage space or data transfer
        quota. Due to the unpredictable usage fluctuations that a bucket might experience, we strongly recommend that
        you update a bucket's bundle only as a long-term strategy, instead of as a short-term, monthly cost-cutting
        measure. Choose a bucket bundle that will provide the bucket with ample storage space and data transfer for a
        long time to come.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateBucketBundle"),
            headers=[
                param[XAmzTargetUpdateBucketBundleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_bucket_bundle_error_mapper,
            request_options=request_options,
        )
