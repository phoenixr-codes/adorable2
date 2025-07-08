# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'adorable2'
copyright = '2025, Jonas da Silva'
author = 'Jonas da Silva'
version = '0.1'
release = '0.1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['myst_parser', 'autodoc2']
templates_path = ['_templates']

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'furo'
html_static_path = ['_static']

# -- Configuration for extensions---------------------------------------------

myst_enable_extensions = ['colon_fence']
autodoc2_output_dir = "api"
autodoc2_packages = ['../../src/adorable']
autodoc2_render_plugin = "myst"
autodoc2_index_template = """API Reference
=============

This page contains auto-generated API reference documentation.

.. toctree::
   :titlesonly:
{% for package in top_level %}
   {{ package }}
{%- endfor %}"""
