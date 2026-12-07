## 2.0.1

-   ``Self`` / ``Never`` 改成 ``from typing import Self as Self`` 直接转出。
    原来是 ``if hasattr(typing, "Self"): Self = typing.Self``，mypy 只看到一次
    变量赋值，判定「不是有效类型」，下游凡是拿它当注解的都报
    ``Variable "pboot.typing._backport.Self" is not valid as a type``。

## 2.0.0

-   Import package renamed to ``pboot.typing``.
-   One import path for the whole typing surface: the backport layer plus
    ``pboot.typing.doc``, ``pboot.typing.annotated_types`` and
    ``pboot.typing.inspection``.
-   Pure Python: no compiled extension, no runtime dependency.

_This changelog starts at the current major release; earlier numbering is retired._
