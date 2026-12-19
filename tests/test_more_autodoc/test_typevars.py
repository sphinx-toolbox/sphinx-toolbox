# stdlib
from typing import TypeVar

# 3rd party
import pytest
from domdf_python_tools.paths import PathPlus
from sphinx.application import Sphinx
from sphinx.events import EventListener
from sphinx.ext.autodoc.directive import AutodocDirective

# this package
from sphinx_toolbox import __version__
from sphinx_toolbox.more_autodoc import typevars
from sphinx_toolbox.testing import run_setup
from tests.common import get_app_config_values


def test_setup():
	setup_ret, directives, roles, additional_nodes, app = run_setup(typevars.setup)

	assert setup_ret == {"parallel_read_safe": True, "version": __version__}

	assert directives == {"autotypevar": AutodocDirective}
	assert roles == {}
	assert additional_nodes == set()

	assert app.registry.documenters["typevar"] == typevars.TypeVarDocumenter

	assert app.events.listeners == {
			"config-inited": [EventListener(id=0, handler=typevars.validate_config, priority=850)],
			}

	assert get_app_config_values(app.config.values["no_unbound_typevars"]) == (True, "env", [bool])


T = TypeVar('T', bound="Item")


class Item:
	pass


@pytest.fixture()
def doc_root(tmp_pathplus: PathPlus) -> None:
	doc_root = tmp_pathplus.parent / "test-typevar-bound"
	doc_root.maybe_make()
	(doc_root / "conf.py").write_lines([
			"extensions = ['sphinx.ext.autodoc', 'sphinx_toolbox.more_autodoc.typevars']",
			])
	(doc_root / "index.rst").write_lines([
			".. autotypevar:: tests.test_more_autodoc.test_typevars.T",
			])


@pytest.mark.usefixtures("doc_root")
@pytest.mark.sphinx("text", testroot="test-typevar-bound")
def test_forward_referenced_bound(app: Sphinx):
	app.build()
	output = (PathPlus(app.outdir) / "index.txt").read_text()
	assert "bound=Item" in output
