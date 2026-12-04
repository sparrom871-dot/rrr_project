"""CLI script for the rrr_project package. This will be called on the command line"""

import click

from rrr_project.rrr_project import hello_world


@click.command()
@click.option("--message", prompt="message", help="Type a message to say")
@click.version_option()
def rrr_project_cli(message):
    """Example script. This function is referenced in setup.cfg"""
    click.echo(hello_world(message))
