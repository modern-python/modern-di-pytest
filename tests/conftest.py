import sys
import sysconfig
import typing

import modern_di
import pytest

from tests.sample import Dependencies, ExtraDependencies


@pytest.fixture
def di_container() -> typing.Iterator[modern_di.Container]:
    with modern_di.Container(groups=[Dependencies, ExtraDependencies]) as container:
        yield container


@pytest.fixture
def di_request_container(
    di_container: modern_di.Container,
) -> typing.Iterator[modern_di.Container]:
    with di_container.build_child_container(scope=modern_di.Scope.REQUEST) as container:
        yield container


@pytest.fixture(scope="session", autouse=True)
def _check_gil_after_tests() -> typing.Iterator[None]:
    yield
    assert (
        sys.version_info < (3, 13) or not sysconfig.get_config_var("Py_GIL_DISABLED") or not sys._is_gil_enabled()  # noqa: SLF001
    ), "GIL was enabled during the test session"
