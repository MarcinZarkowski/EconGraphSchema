import Evidence_pb2 as _Evidence_pb2
import SectorNodes_pb2 as _SectorNodes_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GeoProvenance(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GEO_PROVENANCE_UNSPECIFIED: _ClassVar[GeoProvenance]
    DISCLOSED_COUNTRY: _ClassVar[GeoProvenance]
    CARRIED_FORWARD_10K: _ClassVar[GeoProvenance]
    ESTIMATED_GDP: _ClassVar[GeoProvenance]
    UNALLOCATED: _ClassVar[GeoProvenance]

class SectorProvenance(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SECTOR_PROVENANCE_UNSPECIFIED: _ClassVar[SectorProvenance]
    DISCLOSED_SEGMENT: _ClassVar[SectorProvenance]
    CARRIED_FORWARD_SEGMENT: _ClassVar[SectorProvenance]
    INDUSTRY_FALLBACK: _ClassVar[SectorProvenance]
GEO_PROVENANCE_UNSPECIFIED: GeoProvenance
DISCLOSED_COUNTRY: GeoProvenance
CARRIED_FORWARD_10K: GeoProvenance
ESTIMATED_GDP: GeoProvenance
UNALLOCATED: GeoProvenance
SECTOR_PROVENANCE_UNSPECIFIED: SectorProvenance
DISCLOSED_SEGMENT: SectorProvenance
CARRIED_FORWARD_SEGMENT: SectorProvenance
INDUSTRY_FALLBACK: SectorProvenance

class MacroRevenueEdge(_message.Message):
    __slots__ = ("sector_market_share", "country_market_share", "company_revenue_weight", "revenue", "currency", "scale", "sector_code", "sector_taxonomy", "country_iso", "company_key", "geo_provenance", "segment_evidence", "geography_evidence", "sector_provenance")
    SECTOR_MARKET_SHARE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_MARKET_SHARE_FIELD_NUMBER: _ClassVar[int]
    COMPANY_REVENUE_WEIGHT_FIELD_NUMBER: _ClassVar[int]
    REVENUE_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    SCALE_FIELD_NUMBER: _ClassVar[int]
    SECTOR_CODE_FIELD_NUMBER: _ClassVar[int]
    SECTOR_TAXONOMY_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_ISO_FIELD_NUMBER: _ClassVar[int]
    COMPANY_KEY_FIELD_NUMBER: _ClassVar[int]
    GEO_PROVENANCE_FIELD_NUMBER: _ClassVar[int]
    SEGMENT_EVIDENCE_FIELD_NUMBER: _ClassVar[int]
    GEOGRAPHY_EVIDENCE_FIELD_NUMBER: _ClassVar[int]
    SECTOR_PROVENANCE_FIELD_NUMBER: _ClassVar[int]
    sector_market_share: float
    country_market_share: float
    company_revenue_weight: float
    revenue: float
    currency: str
    scale: int
    sector_code: str
    sector_taxonomy: _SectorNodes_pb2.SectorTaxonomy
    country_iso: str
    company_key: str
    geo_provenance: GeoProvenance
    segment_evidence: _containers.RepeatedCompositeFieldContainer[_Evidence_pb2.EvidenceReference]
    geography_evidence: _containers.RepeatedCompositeFieldContainer[_Evidence_pb2.EvidenceReference]
    sector_provenance: SectorProvenance
    def __init__(self, sector_market_share: _Optional[float] = ..., country_market_share: _Optional[float] = ..., company_revenue_weight: _Optional[float] = ..., revenue: _Optional[float] = ..., currency: _Optional[str] = ..., scale: _Optional[int] = ..., sector_code: _Optional[str] = ..., sector_taxonomy: _Optional[_Union[_SectorNodes_pb2.SectorTaxonomy, str]] = ..., country_iso: _Optional[str] = ..., company_key: _Optional[str] = ..., geo_provenance: _Optional[_Union[GeoProvenance, str]] = ..., segment_evidence: _Optional[_Iterable[_Union[_Evidence_pb2.EvidenceReference, _Mapping]]] = ..., geography_evidence: _Optional[_Iterable[_Union[_Evidence_pb2.EvidenceReference, _Mapping]]] = ..., sector_provenance: _Optional[_Union[SectorProvenance, str]] = ...) -> None: ...

class MacroRevenueEdgesFile(_message.Message):
    __slots__ = ("version", "updated_at", "edges")
    VERSION_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    version: str
    updated_at: int
    edges: _containers.RepeatedCompositeFieldContainer[MacroRevenueEdge]
    def __init__(self, version: _Optional[str] = ..., updated_at: _Optional[int] = ..., edges: _Optional[_Iterable[_Union[MacroRevenueEdge, _Mapping]]] = ...) -> None: ...
