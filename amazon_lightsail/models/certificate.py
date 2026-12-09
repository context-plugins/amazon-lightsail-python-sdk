from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .domain_validation_record import DomainValidationRecord, DomainValidationRecordDict
from .enums.status_certificate import StatusCertificateOrStr
from .renewal_summary import RenewalSummary, RenewalSummaryDict
from .tag_model import TagModel, TagModelDict


class Certificate(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the certificate."""

    name: Optional[str] = UNSET
    """The name of the certificate (my-certificate)."""

    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The domain name of the certificate."""

    status: Optional[StatusCertificateOrStr] = UNSET
    """The validation status of the certificate."""

    serial_number: Optional[str] = Field(default=UNSET, alias="serialNumber")
    """The serial number of the certificate."""

    subject_alternative_names: Optional[list[str]] = Field(default=UNSET, alias="subjectAlternativeNames")
    """An array of strings that specify the alternate domains (example2.com) and subdomains (blog.example.com) of the
    certificate."""

    domain_validation_records: Optional[list[DomainValidationRecord]] = Field(
        default=UNSET, alias="domainValidationRecords"
    )
    """An array of objects that describe the domain validation records of the certificate."""

    request_failure_reason: Optional[str] = Field(default=UNSET, alias="requestFailureReason")
    """The validation failure reason, if any, of the certificate. The following failure reasons are possible:
    NO_AVAILABLE_CONTACTS - This failure applies to email validation, which is not available for Lightsail certificates.
    ADDITIONAL_VERIFICATION_REQUIRED - Lightsail requires additional information to process this certificate request.
    This can happen as a fraud-protection measure, such as when the domain ranks within the Alexa top 1000 websites. To
    provide the required information, use the Amazon Web Services Support Center to contact Amazon Web Services Support.
    You cannot request a certificate"""

    in_use_resource_count: Optional[int] = Field(default=UNSET, alias="inUseResourceCount")
    """The number of Lightsail resources that the certificate is attached to."""

    key_algorithm: Optional[str] = Field(default=UNSET, alias="keyAlgorithm")
    """The algorithm used to generate the key pair (the public and private key) of the certificate."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the certificate was created."""

    issued_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="issuedAt")
    """The timestamp when the certificate was issued."""

    issuer_ca: Optional[str] = Field(default=UNSET, alias="issuerCA")
    """The certificate authority that issued the certificate."""

    not_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="notBefore")
    """The timestamp when the certificate is first valid."""

    not_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="notAfter")
    """The timestamp when the certificate expires."""

    eligible_to_renew: Optional[str] = Field(default=UNSET, alias="eligibleToRenew")
    """The renewal eligibility of the certificate."""

    renewal_summary: Optional[RenewalSummary] = Field(default=UNSET, alias="renewalSummary")
    revoked_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="revokedAt")
    """The timestamp when the certificate was revoked. This value is present only when the certificate status is
    REVOKED."""

    revocation_reason: Optional[str] = Field(default=UNSET, alias="revocationReason")
    """The reason the certificate was revoked. This value is present only when the certificate status is REVOKED."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about your Lightsail
    certificate. This code enables our support team to look up your Lightsail information more easily."""


class CertificateDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    domain_name: NotRequired[str]
    status: NotRequired[StatusCertificateOrStr]
    serial_number: NotRequired[str]
    subject_alternative_names: NotRequired[list[str]]
    domain_validation_records: NotRequired[list[DomainValidationRecordDict]]
    request_failure_reason: NotRequired[str]
    in_use_resource_count: NotRequired[int]
    key_algorithm: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    issued_at: NotRequired[RFC3339DateTime]
    issuer_ca: NotRequired[str]
    not_before: NotRequired[RFC3339DateTime]
    not_after: NotRequired[RFC3339DateTime]
    eligible_to_renew: NotRequired[str]
    renewal_summary: NotRequired[RenewalSummaryDict]
    revoked_at: NotRequired[RFC3339DateTime]
    revocation_reason: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    support_code: NotRequired[str]
