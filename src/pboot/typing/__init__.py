"""The type-system helpers the pboot stack is written against.

Four cooperating layers sit behind one import path:

======================  ==============================================
``pboot.typing``        backport layer for newer typing constructs (PSF-2.0)
``pboot.typing.doc``    documentation-string metadata (MIT)
``pboot.typing.annotated_types``  annotation constraints (MIT)
``pboot.typing.inspection``  runtime type introspection (MIT)
======================  ==============================================

Everything the backport layer exports is re-exported here, so a single
``from pboot.typing import Self`` covers the whole typing surface.
"""

from ._backport import *  # noqa: F403
from ._backport import __all__ as _backport_all
from .doc import Doc as Doc

__version__ = "2.0.0"

__all__ = [*_backport_all, "Doc"]