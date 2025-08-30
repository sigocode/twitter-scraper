import typer
import pandas as pd
from .scrape import scrape
from .process import run as process_run
from .storage import write_parquet

app = typer.Typer(no_args_is_help=True)

@app.command("scrape")
def scrape_cmd(
    hashtags: str = "#nifty50,#sensex",
    hours: int = 24,
    max_items: int = 50,
    out: str = "data/tweets.parquet",
):
    """Scrape tweets and save as parquet"""
    tags = [t.strip() for t in hashtags.split(",") if t.strip()]
    df = scrape(tags, hours=hours, max_items=max_items)
    write_parquet(df, out)
    print(f"[green]✅ scraped {len(df)} tweets -> {out}[/green]")

@app.command("process")
def process_cmd(inp: str, out: str):
    """Clean & dedupe tweets parquet"""
    df = pd.read_parquet(inp)
    dfp = process_run(df, out)
    print(f"[green]✅ processed -> {out} ({len(dfp)} rows)[/green]")

if __name__ == "__main__":
    app()
