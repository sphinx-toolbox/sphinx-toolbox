# From Pygments 2.13.0
# 2-Clause BSD Licence
# See https://github.com/pygments/pygments/blob/77a939e97337d85c9479232f426549bd27798685/LICENSE
# and https://github.com/pygments/pygments/blob/77a939e97337d85c9479232f426549bd27798685/AUTHORS

# stdlib
import importlib

# 3rd party
from pygments.lexer import bygroups, include  # type: ignore[import-untyped]
from pygments.lexers import shell  # type: ignore[import-untyped]
from pygments.token import (  # type: ignore[import-untyped]
		Comment,
		Keyword,
		Name,
		Number,
		Operator,
		Punctuation,
		String,
		Text
		)
from sphinx.application import Sphinx

__all__ = ["BashLexer", "setup_custom_bash_lexer"]


class BashLexer(shell.BashLexer):  # noqa: D101

	tokens = {
			"root": [
					include("basic"),
					(r'`', String.Backtick, "backticks"),
					include("data"),
					include("interp"),
					],
			"interp": [
					(r'\$\(\(', Keyword, "math"),
					(r'\$\(', Keyword, "paren"),
					(r'\$\{#?', String.Interpol, "curly"),
					(r'\$[a-zA-Z_]\w*', Name.Variable),  # user variable
					(r'\$(?:\d+|[#$?!_*@-])', Name.Variable),  # builtin
					(r'\$', Text),
					],
			"basic": [
					(
							r'\b(if|fi|else|while|in|do|done|for|then|return|function|case|'
							r'select|continue|until|esac|elif)(\s*)\b',
							bygroups(Keyword, Text),
							),
					(
							r'\b(alias|bg|bind|break|builtin|caller|cd|command|compgen|'
							r'complete|declare|dirs|disown|echo|enable|eval|exec|exit|'
							r'export|false|fc|fg|getopts|hash|help|history|jobs|kill|let|'
							r'local|logout|popd|printf|pushd|pwd|read|readonly|set|shift|'
							r'shopt|source|suspend|test|time|times|trap|true|type|typeset|'
							r'ulimit|umask|unalias|unset|wait)(?=[\s)`])',
							Name.Builtin,
							),
					(r'\A#!.+\n', Comment.Hashbang),
					(r'#.*\n', Comment.Single),
					(r'\\[\w\W]', String.Escape),
					(r'(\b\w+)(\s*)(\+?=)', bygroups(Name.Variable, Text, Operator)),
					(r'[\[\]{}()=]', Operator),
					(r'<<<', Operator),  # here-string
					(r'<<-?\s*(\'?)\\?(\w+)[\w\W]+?\2', String),
					(r'&&|\|\|', Operator),
					],
			"data": [
					(r'(?s)\$?"(\\.|[^"\\$])*"', String.Double),
					(r'"', String.Double, "string"),
					(r"(?s)\$'(\\\\|\\[0-7]+|\\.|[^'\\])*'", String.Single),
					(r"(?s)'.*?'", String.Single),
					(r';', Punctuation),
					(r'&', Punctuation),
					(r'\|', Punctuation),
					(r'\s+', Text),
					(r'\d+\b', Number),
					(r'[^=\s\[\]{}()$"\'`\\<&|;]+', Text),
					(r'<', Text),
					],
			"string": [
					(r'"', String.Double, "#pop"),
					(r'(?s)(\\\\|\\[0-7]+|\\.|[^"\\$])+', String.Double),
					include("interp"),
					],
			"curly": [
					(r'\}', String.Interpol, "#pop"),
					(r':-', Keyword),
					(r'\w+', Name.Variable),
					(r'[^}:"\'`$\\]+', Punctuation),
					(r':', Punctuation),
					include("root"),
					],
			"paren": [
					(r'\)', Keyword, "#pop"),
					include("root"),
					],
			"math": [
					(r'\)\)', Keyword, "#pop"),
					(r'[-+*/%^|&]|\*\*|\|\|', Operator),
					(r'\d+#\d+', Number),
					(r'\d+#(?! )', Number),
					(r'\d+', Number),
					include("root"),
					],
			"backticks": [
					(r'`', String.Backtick, "#pop"),
					include("root"),
					],
			}


def setup_custom_bash_lexer(app: Sphinx) -> None:
	"""
	Setup the custom bash lexer which preserves whitespace.

	:param app:
	"""

	# Ensure the custom lexer, which preserves whitespace, is set up
	app.add_lexer("bash", BashLexer)

	try:
		# 3rd party
		import sphinx_prompt
	except ImportError:
		sphinx_prompt = importlib.import_module("sphinx-prompt")

	sphinx_prompt.LEXERS["bash"] = BashLexer
