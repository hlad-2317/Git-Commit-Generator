"""Main entry point for the AI commit generator CLI."""

import click
from ai_commit_generator import __version__


@click.command()
@click.option(
    "--provider",
    type=click.Choice(["openai", "gemini", "claude"], case_sensitive=False),
    help="LLM provider to use for generating commit messages",
)
@click.option(
    "--auto-commit",
    is_flag=True,
    help="Skip interactive confirmation and commit immediately",
)
@click.version_option(version=__version__)
def main(provider: str | None, auto_commit: bool) -> int:
    """
    AI-powered git commit message generator.
    
    Analyzes staged git changes and generates conventional commit messages
    using LLM APIs.
    """
    click.echo("🚀 AI Commit Generator")
    
    # TODO: Implement main workflow
    # 1. Validate git repository
    # 2. Get staged diff
    # 3. Analyze and truncate diff
    # 4. Load configuration
    # 5. Create LLM client
    # 6. Generate commit message
    # 7. Validate and format message
    # 8. Display and prompt user (or auto-commit)
    # 9. Execute commit if confirmed
    
    return 0


if __name__ == "__main__":
    exit(main())
