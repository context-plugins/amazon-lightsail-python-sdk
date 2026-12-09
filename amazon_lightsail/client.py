from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import Account
from .apis.alarms import Alarms
from .apis.blockstorage import Blockstorage
from .apis.blueprints import Blueprints
from .apis.buckets import Buckets
from .apis.bundles import Bundles
from .apis.certificates import Certificates
from .apis.contact_methods import ContactMethods
from .apis.container_services import ContainerServices
from .apis.cost_estimate_api import CostEstimateApi
from .apis.distributions import Distributions
from .apis.domains import Domains
from .apis.instances import Instances
from .apis.keypairs import Keypairs
from .apis.load_balancers import LoadBalancers
from .apis.operations import Operations
from .apis.regions import Regions
from .apis.relational_databases import RelationalDatabases
from .apis.setup import Setup
from .apis.snapshots import Snapshots
from .apis.static_ips import StaticIps
from .apis.tags import Tags
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonLightsailClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonLightsailClient(BaseAmazonLightsailClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def account(self) -> Account:
        return Account(self._raw_client, self._server, self._auth)

    @cached_property
    def alarms(self) -> Alarms:
        return Alarms(self._raw_client, self._server, self._auth)

    @cached_property
    def blockstorage(self) -> Blockstorage:
        return Blockstorage(self._raw_client, self._server, self._auth)

    @cached_property
    def blueprints(self) -> Blueprints:
        return Blueprints(self._raw_client, self._server, self._auth)

    @cached_property
    def buckets(self) -> Buckets:
        return Buckets(self._raw_client, self._server, self._auth)

    @cached_property
    def bundles(self) -> Bundles:
        return Bundles(self._raw_client, self._server, self._auth)

    @cached_property
    def certificates(self) -> Certificates:
        return Certificates(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_methods(self) -> ContactMethods:
        return ContactMethods(self._raw_client, self._server, self._auth)

    @cached_property
    def container_services(self) -> ContainerServices:
        return ContainerServices(self._raw_client, self._server, self._auth)

    @cached_property
    def cost_estimate_api(self) -> CostEstimateApi:
        return CostEstimateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def distributions(self) -> Distributions:
        return Distributions(self._raw_client, self._server, self._auth)

    @cached_property
    def domains(self) -> Domains:
        return Domains(self._raw_client, self._server, self._auth)

    @cached_property
    def instances(self) -> Instances:
        return Instances(self._raw_client, self._server, self._auth)

    @cached_property
    def keypairs(self) -> Keypairs:
        return Keypairs(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancers(self) -> LoadBalancers:
        return LoadBalancers(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def regions(self) -> Regions:
        return Regions(self._raw_client, self._server, self._auth)

    @cached_property
    def relational_databases(self) -> RelationalDatabases:
        return RelationalDatabases(self._raw_client, self._server, self._auth)

    @cached_property
    def setup(self) -> Setup:
        return Setup(self._raw_client, self._server, self._auth)

    @cached_property
    def snapshots(self) -> Snapshots:
        return Snapshots(self._raw_client, self._server, self._auth)

    @cached_property
    def static_ips(self) -> StaticIps:
        return StaticIps(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonLightsailClient
