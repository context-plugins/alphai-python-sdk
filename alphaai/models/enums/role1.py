from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Role1(str, Enum):
    """The reporting company's side of the event: ``acquirer``, ``target`` or ``seller`` in a deal (``seller`` when it
    sells a business, assets or a stake of its own, since 2026-11-16), ``customer`` or ``supplier`` in a contract,
    ``issuer`` for its own securities and corporate actions. ``null`` when not established."""

    ISSUER = "issuer"
    ACQUIRER = "acquirer"
    TARGET = "target"
    SELLER = "seller"
    CUSTOMER = "customer"
    SUPPLIER = "supplier"
    OTHER = "other"

    __str__ = str.__str__


Role1OrStr: TypeAlias = Annotated[Role1 | str, open_enum_validator(Role1)]
