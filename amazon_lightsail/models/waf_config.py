from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .waf_rule import WafRule, WafRuleDict


class WafConfig(SdkBaseModel):
    is_waf_enabled: Optional[bool] = Field(default=UNSET, alias="isWafEnabled")
    """Specifies whether WAF is enabled for the distribution."""

    waf_rules: Optional[list[WafRule]] = Field(default=UNSET, alias="wafRules")
    """An array of objects that describe the WAF rule groups enabled for the distribution."""


class WafConfigDict(TypedDict):
    is_waf_enabled: NotRequired[bool]
    waf_rules: NotRequired[list[WafRuleDict]]
