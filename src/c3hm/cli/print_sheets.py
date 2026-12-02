from pathlib import Path

import click

from c3hm.export import ExportError, export_print_sheets
from c3hm.storage import Workspace, WorkspaceError


@click.command(
    name="print-sheets",
    help="Écrit sortie/fiches.pdf : la grille complète, puis une fiche vierge par étudiant (par équipe), à imprimer.",
)
@click.argument("directory", type=click.Path(file_okay=False, dir_okay=True, path_type=Path), default=".")
def print_sheets_command(directory: Path):
    try:
        path = export_print_sheets(Workspace(directory))
    except (ExportError, WorkspaceError) as e:
        raise click.ClickException(str(e)) from e
    click.echo(f"Fiches à imprimer : {path}")
