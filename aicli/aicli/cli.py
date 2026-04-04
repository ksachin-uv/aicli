import sys

import click

from . import config, executor, history, translator


@click.command()
@click.argument("query", required=False)
@click.option("-e", "--explain", "explain_flag", is_flag=True, help="Explain the command before running")
@click.option("--no-history", is_flag=True, help="Don't save this command to history")
@click.option("--history", "show_history", is_flag=True, help="Show recent command history")
@click.option("--clear-history", is_flag=True, help="Clear all history")
@click.option("--configure", is_flag=True, help="Configure API key and settings")
def main(query, explain_flag, no_history, show_history, clear_history, configure):
    """Translate natural language to shell commands using AI."""
    if configure:
        config.configure_interactive()
        return

    if clear_history:
        history.clear()
        click.echo("History cleared.")
        return

    if show_history:
        rows = history.list_recent()
        if not rows:
            click.echo("No history yet.")
            return
        for q, cmd, ts in rows:
            click.echo(f"  {ts[:16]}  {click.style(q, fg='cyan')} → {cmd}")
        return

    if not query:
        click.echo("Usage: aicli \"<natural language query>\"")
        click.echo("       aicli --configure")
        click.echo("       aicli --history")
        return

    cfg = config.load_config()
    if not cfg["api_key"]:
        click.echo("No API key configured. Run: aicli --configure")
        sys.exit(1)

    # Check history for cached result
    if cfg["history_enabled"] and not no_history:
        cached = history.search(query)
        if cached:
            click.echo(f"(from history) ", nl=False)

    # Translate
    try:
        click.echo("Translating...", nl=False)
        command = translator.translate(query, cfg["api_key"], cfg["model"])
        click.echo(f"\r\033[K", nl=False)  # clear "Translating..." line
    except Exception as e:
        click.echo(f"\nError: {e}")
        sys.exit(1)

    # Explain if requested
    if explain_flag:
        try:
            explanation = translator.explain(command, cfg["api_key"], cfg["model"])
            click.echo(f"{click.style('Explanation:', fg='yellow')} {explanation}")
        except Exception as e:
            click.echo(f"Could not explain: {e}")

    # Editable prompt
    click.echo("Edit the command below and press Enter to run (empty to cancel):")
    final_command = executor.editable_prompt(command)

    if not final_command:
        click.echo("Cancelled.")
        return

    # Save to history
    if cfg["history_enabled"] and not no_history:
        history.save(query, final_command)

    # Execute
    exit_code = executor.execute(final_command)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
