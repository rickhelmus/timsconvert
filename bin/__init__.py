"""Command-line and GUI entry-point package.

Keep package initialization free of GUI imports so importing ``bin.cmd`` does
not load Qt as a side effect. The GUI entry point imports its dependencies in
``bin.gui``.
"""
