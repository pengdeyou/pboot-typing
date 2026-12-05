# pboot-typing

The type-system layer the [pboot-web](https://gitee.com/pboot-org/pboot) stack is
written against. Three upstream projects, vendored unmodified except for their
import lines:

| Module | Upstream | Version | License |
| --- | --- | --- | --- |
| `pboot_web.typing` | typing_extensions | 4.16.0 | PSF-2.0 |
| `pboot_web.typing.annotated_types` | annotated_types | 0.8.0 | MIT |
| `pboot_web.typing.doc` | annotated_doc | 0.0.7 | MIT |
| `pboot_web.typing.inspection` | typing_inspection | 0.4.5 | MIT |

Nothing is reimplemented, so behaviour is byte-for-byte what upstream does —
including the `typing` vs `typing_extensions` discrimination that pydantic
depends on. Only `import typing_extensions` and `from typing_extensions import`
became `pboot_web.typing`; `_backport.py` itself is a straight copy of the upstream
single-module release, so `diff` against it still works.

## Why one package

`typing_extensions` is a single module, `annotated_types` another 416 lines,
`typing_inspection` three files, `annotated_doc` two files and thirty-nine lines. Keeping them as three separate
distributions costs three PyPI projects, three release flows and three version
pins for code that only the pboot-web packages consume. Keeping them *out* of pboot-web
would force pboot-web, pboot-kernel and pboot-validator to vendor three private
copies of the same code and drift apart.

## Use

```python
from pboot_web.typing import Self, override, deprecated
from pboot_web.typing.doc import Doc
from pboot_web.typing.inspection.introspection import get_type_hints, is_annotated

def handler(name: Annotated[str, Doc("Who to greet")]) -> None: ...
```

This package is a component of pboot-web, not a general-purpose replacement for
typing_extensions — it has no compatibility promise of its own.

## Licenses

`LICENSE.typing_extensions`, `LICENSE.typing_inspection` and
`LICENSE.annotated_doc` carry the original notices and must ship with every
wheel and sdist.