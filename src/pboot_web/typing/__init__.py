"""The type-system helpers the pboot stack is written against.

Three upstream projects live here, unmodified except for their import lines:

======================  ==============================================
``pboot_web.typing``        typing_extensions 4.16.0 (PSF-2.0)
``pboot_web.typing.doc``    annotated_doc 0.0.7 (MIT)
``pboot_web.typing.annotated_types``  annotated_types 0.8.0 (MIT)
``pboot_web.typing.inspection``  typing_inspection 0.4.5 (MIT)
======================  ==============================================

Everything typing_extensions exports is re-exported from this package, so
``from pboot_web.typing import Self`` replaces ``from typing_extensions import
Self`` without further changes.
"""

from ._backport import *  # noqa: F403
from ._backport import __all__ as _backport_all
from .doc import Doc as Doc

__version__ = "2.0.0"

__all__ = [*_backport_all, "Doc"]