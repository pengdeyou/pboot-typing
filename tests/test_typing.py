from typing import Annotated, Any, List, Literal, Optional, Union

import pytest

import pboot_web.typing as te
from pboot_web.typing.doc import Doc
from pboot_web.typing.inspection.introspection import (
    AnnotationSource,
    ForbiddenQualifier,
    get_literal_values,
    inspect_annotation,
    is_union_origin,
)


def test_every_exported_name_resolves() -> None:
    missing = [name for name in te.__all__ if not hasattr(te, name)]
    assert missing == []


def test_star_import_is_all() -> None:
    namespace: dict[str, Any] = {}
    exec("from pboot_web.typing import *", namespace)
    exported = {name for name in namespace if not name.startswith("__")}
    assert exported == set(te.__all__)


def test_version_is_a_string() -> None:
    assert te.__version__ == "2.0.0"


def test_backport_behaves_like_the_stdlib_where_it_overlaps() -> None:
    assert te.get_origin(List[int]) is list
    assert te.get_args(Union[int, str]) == (int, str)


def test_deprecated_emits_a_warning() -> None:
    @te.deprecated("use something else")
    def old() -> int:
        return 1

    with pytest.warns(DeprecationWarning):
        assert old() == 1


def test_typeddict_is_recognised() -> None:
    class Movie(te.TypedDict):
        name: str

    assert te.is_typeddict(Movie)
    assert te.get_type_hints(Movie) == {"name": str}


def test_typeddict_is_distinguished_from_a_plain_class() -> None:
    class Plain:
        name: str

    assert not te.is_typeddict(Plain)


def test_doc_records_its_text() -> None:
    doc = Doc("Who to say hi to")
    assert doc.documentation == "Who to say hi to"
    assert repr(doc) == "Doc('Who to say hi to')"
    assert doc == Doc("Who to say hi to")
    assert hash(doc) == hash(Doc("Who to say hi to"))


def test_doc_is_positional_only() -> None:
    with pytest.raises(TypeError):
        Doc(documentation="x")  # type: ignore[call-arg]


def test_doc_survives_as_annotated_metadata() -> None:
    hint = Annotated[int, Doc("a number")]
    assert te.get_origin(hint) is Annotated
    assert hint.__metadata__[0].documentation == "a number"


def test_inspect_annotation_takes_the_metadata_apart() -> None:
    inspected = inspect_annotation(
        Annotated[Optional[int], Doc("a number")],
        annotation_source=AnnotationSource.ANY,
    )
    assert inspected.metadata[0].documentation == "a number"
    assert inspected.qualifiers == set()
    assert inspected.type == Optional[int]


def test_inspect_annotation_strips_a_qualifier() -> None:
    inspected = inspect_annotation(te.Final[int], annotation_source=AnnotationSource.ANY)
    assert inspected.type is int
    assert inspected.qualifiers == {"final"}


def test_forbidden_qualifier_is_raised_for_an_assignment() -> None:
    with pytest.raises(ForbiddenQualifier):
        inspect_annotation(te.Final[int], annotation_source=AnnotationSource.FUNCTION)


def test_literal_values_are_listed() -> None:
    assert list(get_literal_values(Literal[1, "a", True])) == [1, "a", True]


def test_union_origin_is_detected() -> None:
    assert is_union_origin(te.get_origin(int | None))
    assert not is_union_origin(te.get_origin(List[int]))


def test_literal_is_shared_with_typing() -> None:
    assert te.get_origin(Literal["a"]) is Literal

def test_annotated_types_are_reexported_verbatim() -> None:
    from pboot_web.typing.annotated_types import Gt, Len, Predicate

    assert Gt(1).gt == 1
    assert Len(2, 4).min_length == 2
    assert Predicate(str.islower).func is str.islower


def test_annotated_types_grouped_metadata_is_iterable() -> None:
    from pboot_web.typing.annotated_types import Interval

    interval = Interval(ge=0, le=10)
    assert [type(item).__name__ for item in interval] == ["Ge", "Le"]
