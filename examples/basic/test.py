import re

from jinja2 import Environment
from jinja2.loaders import DictLoader


def collapse_blank_lines(source: str, name: str) -> str:
    """Collapse runs of blank lines in template source to a single
    blank line.  Keeps template output compact without requiring manual
    whitespace control tags.
    """
    return re.sub(r"\n{3,}", "\n\n", source)


def strip_source_comments(source: str, name: str) -> str:
    """Strip HTML comments that are used for developer documentation
    but should not appear in rendered output.
    """
    return re.sub(r"<!--.*?-->", "", source, flags=re.DOTALL)


templates = {
    "child.html": """\
{% extends default_layout or 'default.html' %}
{% import 'helpers.html' as helpers %}
{% macro get_the_answer() %}42{% endmacro %}
{% set title = 'Hello World' %}
{% block body %}
    {{ get_the_answer() }}
    {{ helpers.conspirate() }}
    <!-- internal dev note: check alignment -->
    {{ helpers.summarize(items) }}
{% endblock %}
""",
    "default.html": """\
<!doctype html>
<title>{{ title }}</title>
{% block body %}{% endblock %}
""",
    "helpers.html": """\
{% macro conspirate() %}23{% endmacro %}
{% macro summarize(items) %}
{%- if items %}
  {% for item in items %}* {{ item }}
  {% endfor %}
{%- else %}(no items){%- endif %}
{% endmacro %}
""",
}

env = Environment(
    loader=DictLoader(
        templates,
        preprocessors=[strip_source_comments, collapse_blank_lines],
    ),
    keep_trailing_newline=True,
)

tmpl = env.get_template("child.html")
print(tmpl.render(items=["alpha", "beta", "gamma"]))
