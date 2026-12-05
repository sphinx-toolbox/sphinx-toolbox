# From Pygments 2.18.0
# 2-Clause BSD Licence
# See https://github.com/pygments/pygments/blob/77a939e97337d85c9479232f426549bd27798685/LICENSE
# and https://github.com/pygments/pygments/blob/77a939e97337d85c9479232f426549bd27798685/AUTHORS

# 3rd party
from pygments.lexer import bygroups, default, include
from pygments.lexers import python
from pygments.token import Comment, Keyword, Name, Operator, String, Text, Whitespace
from sphinx.application import Sphinx

__all__ = ["PythonLexer", "setup_custom_python_lexer"]


class PythonLexer(python.PythonLexer):

	tokens = {
			"root": [
					(r'\n', Text),
					(
							r'^(\s*)([rRuUbB]{,2})("""(?:.|\n)*?""")',
							bygroups(Text, String.Affix, String.Doc),
							),
					(
							r"^(\s*)([rRuUbB]{,2})('''(?:.|\n)*?''')",
							bygroups(Text, String.Affix, String.Doc),
							),
					(r'\A#!.+$', Comment.Hashbang),
					(r'#.*$', Comment.Single),
					(r'\\\n', Text),
					(r'\\', Text),
					include("keywords"),
					include("soft-keywords"),
					(r'(def)((?:\s|\\\s)+)', bygroups(Keyword, Text), "funcname"),
					(r'(class)((?:\s|\\\s)+)', bygroups(Keyword, Text), "classname"),
					(
							r'(from)((?:\s|\\\s)+)',
							bygroups(Keyword.Namespace, Text),
							"fromimport",
							),
					(
							r'(import)((?:\s|\\\s)+)',
							bygroups(Keyword.Namespace, Text),
							"import",
							),
					include("expr"),
					],
			"expr": python.PythonLexer.tokens["expr"],
			"expr-inside-fstring": python.PythonLexer.tokens["expr-inside-fstring"],
			"expr-inside-fstring-inner": python.PythonLexer.tokens["expr-inside-fstring-inner"],
			"expr-keywords": python.PythonLexer.tokens["expr-keywords"],
			"keywords": python.PythonLexer.tokens["keywords"],
			"soft-keywords": python.PythonLexer.tokens["soft-keywords"],
			"soft-keywords-inner": python.PythonLexer.tokens["soft-keywords-inner"],
			"builtins": python.PythonLexer.tokens["builtins"],
			"magicfuncs": python.PythonLexer.tokens["magicfuncs"],
			"magicvars": python.PythonLexer.tokens["magicvars"],
			"numbers": python.PythonLexer.tokens["numbers"],
			"name": python.PythonLexer.tokens["name"],
			"funcname": python.PythonLexer.tokens["funcname"],
			"classname": python.PythonLexer.tokens["classname"],
			"import": [
					(r'(\s+)(as)(\s+)', bygroups(Text, Keyword, Text)),
					(r'\.', Name.Namespace),
					(python.PythonLexer.uni_name, Name.Namespace),
					(r'(\s*)(,)(\s*)', bygroups(Text, Operator, Text)),
					default("#pop"),  # all else: go back
					],
			"fromimport": [
					(r'(\s+)(import)\b', bygroups(Text, Keyword.Namespace), "#pop"),
					(r'\.', Name.Namespace),

					# if None occurs here, it's "raise x from None", since None can

					# never be a module name
					(r'None\b', Keyword.Constant, "#pop"),
					(python.PythonLexer.uni_name, Name.Namespace),
					default("#pop"),
					],
			"rfstringescape": python.PythonLexer.tokens["rfstringescape"],
			"fstringescape": python.PythonLexer.tokens["fstringescape"],
			"bytesescape": python.PythonLexer.tokens["bytesescape"],
			"stringescape": python.PythonLexer.tokens["stringescape"],
			"fstrings-single": python.PythonLexer.tokens["fstrings-single"],
			"fstrings-double": python.PythonLexer.tokens["fstrings-double"],
			"strings-single": python.PythonLexer.tokens["strings-single"],
			"strings-double": python.PythonLexer.tokens["strings-double"],
			"dqf": python.PythonLexer.tokens["dqf"],
			"sqf": python.PythonLexer.tokens["sqf"],
			"dqs": python.PythonLexer.tokens["dqs"],
			"sqs": python.PythonLexer.tokens["sqs"],
			"tdqf": python.PythonLexer.tokens["tdqf"],
			"tsqf": python.PythonLexer.tokens["tsqf"],
			"tdqs": python.PythonLexer.tokens["tdqs"],
			"tsqs": python.PythonLexer.tokens["tsqs"],
			}


def setup_custom_python_lexer(app: Sphinx):
	"""
	Setup the custom Python lexer which preserves whitespace.

	:param app:
	"""

	# Ensure the custom lexer, which preserves whitespace, is set up
	app.add_lexer("python", PythonLexer)
	# sphinx_prompt.LEXERS["python"] = PythonLexer
