## 2.0.0

- Import package renamed to ``pboot_web.typing``.

pboot-typing
============

Version 1.1.0
-------------

annotated_types 0.8.0 joins the package as ``pboot_web.typing.annotated_types``,
copied verbatim: it only imports the standard library, so nothing had to
change. pboot-validator used twelve names from it (``Gt``, ``Len``,
``Predicate``, the ``GroupedMetadata`` machinery) and was the only consumer.

Version 1.0.0
-------------

First release. Three upstream projects are vendored as one distribution, since
they are three pieces of the same layer and only the pboot-web packages consume
them.

-   ``pboot_web.typing`` is typing_extensions 4.16.0, copied verbatim as
    ``_backport.py`` and re-exported from ``__init__``. ``__all__`` is upstream's
    plus ``Doc``.
-   ``pboot_web.typing.doc`` is annotated_doc 0.0.7.
-   ``pboot_web.typing.inspection`` is typing_inspection 0.4.5.

Only the import lines changed: ``import typing_extensions`` and
``from typing_extensions import ...`` became ``pboot_web.typing``. The
``typing``-vs-``typing_extensions`` comparison inside ``typing_objects`` still
runs, against this package instead of the original module, which is what
pydantic needs.

Licenses are PSF-2.0 for the typing_extensions part and MIT for the other two;
the distribution declares ``PSF-2.0 AND MIT`` and ships all three notices.