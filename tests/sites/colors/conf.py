"""Test conf file."""

from docutils import nodes


def wrapped_code_link(name, rawtext, text, *args, **kwargs):
    """Create ``<a><span><code>``, like MyST does for links with code as their text."""
    span = nodes.inline("", "", nodes.literal(text, text))
    return [nodes.reference("", "", span, refuri="https://pydata.org")], []


def setup(app):
    """Add a role for links that can't be written in rST."""
    app.add_role("wrapped-code-link", wrapped_code_link)


# -- Project information -----------------------------------------------------

project = "PyData Tests"
copyright = "2020, Pydata community"
author = "Pydata community"

root_doc = "index"

# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = []
html_theme = "pydata_sphinx_theme"
html_copy_source = True
html_sourcelink_suffix = ""

# see https://github.com/sphinx-doc/sphinx/issues/13462
linkcheck_allowed_redirects = {}
