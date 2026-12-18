from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class Evidence(_message.Message):
    __slots__ = ("file_accession", "id", "text", "document", "mention")
    FILE_ACCESSION_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    MENTION_FIELD_NUMBER: _ClassVar[int]
    file_accession: str
    id: str
    text: str
    document: str
    mention: str
    def __init__(self, file_accession: _Optional[str] = ..., id: _Optional[str] = ..., text: _Optional[str] = ..., document: _Optional[str] = ..., mention: _Optional[str] = ...) -> None: ...

class EvidenceReference(_message.Message):
    __slots__ = ("file_accession", "id")
    FILE_ACCESSION_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    file_accession: str
    id: str
    def __init__(self, file_accession: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...
