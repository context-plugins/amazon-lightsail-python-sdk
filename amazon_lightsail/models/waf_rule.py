from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .waf_acfp_config import WafAcfpConfig, WafAcfpConfigDict
from .waf_atp_config import WafAtpConfig, WafAtpConfigDict
from .waf_bot_control_config import WafBotControlConfig, WafBotControlConfigDict


class WafRule(SdkBaseModel):
    name: str
    """The name of the WAF rule group (for example, AWSManagedRulesCommonRuleSet). For the WAF rule groups that you can
    specify for each bundle, see the wafRules parameter of the CreateDistribution action."""

    atp_config: Optional[WafAtpConfig] = Field(default=UNSET, alias="atpConfig")
    acfp_config: Optional[WafAcfpConfig] = Field(default=UNSET, alias="acfpConfig")
    bot_control_config: Optional[WafBotControlConfig] = Field(default=UNSET, alias="botControlConfig")


class WafRuleDict(TypedDict):
    name: str
    atp_config: NotRequired[WafAtpConfigDict]
    acfp_config: NotRequired[WafAcfpConfigDict]
    bot_control_config: NotRequired[WafBotControlConfigDict]
