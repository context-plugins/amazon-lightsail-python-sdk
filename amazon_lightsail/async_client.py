from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import AsyncAccount
from .apis.alarms import AsyncAlarms
from .apis.blockstorage import AsyncBlockstorage
from .apis.blueprints import AsyncBlueprints
from .apis.buckets import AsyncBuckets
from .apis.bundles import AsyncBundles
from .apis.certificates import AsyncCertificates
from .apis.contact_methods import AsyncContactMethods
from .apis.container_services import AsyncContainerServices
from .apis.cost_estimate_api import AsyncCostEstimateApi
from .apis.distributions import AsyncDistributions
from .apis.domains import AsyncDomains
from .apis.instances import AsyncInstances
from .apis.keypairs import AsyncKeypairs
from .apis.load_balancers import AsyncLoadBalancers
from .apis.operations import AsyncOperations
from .apis.regions import AsyncRegions
from .apis.relational_databases import AsyncRelationalDatabases
from .apis.setup import AsyncSetup
from .apis.snapshots import AsyncSnapshots
from .apis.static_ips import AsyncStaticIps
from .apis.tags import AsyncTags
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonLightsailClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonLightsailClient(BaseAmazonLightsailClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonLightsailClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_LIGHTSAIL_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def account(self) -> AsyncAccount:
        return AsyncAccount(self._raw_client, self._server, self._auth)

    @cached_property
    def alarms(self) -> AsyncAlarms:
        return AsyncAlarms(self._raw_client, self._server, self._auth)

    @cached_property
    def blockstorage(self) -> AsyncBlockstorage:
        return AsyncBlockstorage(self._raw_client, self._server, self._auth)

    @cached_property
    def blueprints(self) -> AsyncBlueprints:
        return AsyncBlueprints(self._raw_client, self._server, self._auth)

    @cached_property
    def buckets(self) -> AsyncBuckets:
        return AsyncBuckets(self._raw_client, self._server, self._auth)

    @cached_property
    def bundles(self) -> AsyncBundles:
        return AsyncBundles(self._raw_client, self._server, self._auth)

    @cached_property
    def certificates(self) -> AsyncCertificates:
        return AsyncCertificates(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_methods(self) -> AsyncContactMethods:
        return AsyncContactMethods(self._raw_client, self._server, self._auth)

    @cached_property
    def container_services(self) -> AsyncContainerServices:
        return AsyncContainerServices(self._raw_client, self._server, self._auth)

    @cached_property
    def cost_estimate_api(self) -> AsyncCostEstimateApi:
        return AsyncCostEstimateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def distributions(self) -> AsyncDistributions:
        return AsyncDistributions(self._raw_client, self._server, self._auth)

    @cached_property
    def domains(self) -> AsyncDomains:
        return AsyncDomains(self._raw_client, self._server, self._auth)

    @cached_property
    def instances(self) -> AsyncInstances:
        return AsyncInstances(self._raw_client, self._server, self._auth)

    @cached_property
    def keypairs(self) -> AsyncKeypairs:
        return AsyncKeypairs(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancers(self) -> AsyncLoadBalancers:
        return AsyncLoadBalancers(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def regions(self) -> AsyncRegions:
        return AsyncRegions(self._raw_client, self._server, self._auth)

    @cached_property
    def relational_databases(self) -> AsyncRelationalDatabases:
        return AsyncRelationalDatabases(self._raw_client, self._server, self._auth)

    @cached_property
    def setup(self) -> AsyncSetup:
        return AsyncSetup(self._raw_client, self._server, self._auth)

    @cached_property
    def snapshots(self) -> AsyncSnapshots:
        return AsyncSnapshots(self._raw_client, self._server, self._auth)

    @cached_property
    def static_ips(self) -> AsyncStaticIps:
        return AsyncStaticIps(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonLightsailClient
