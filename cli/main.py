import typer
import asyncio
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from core.llm_client import generate_reasoning_paths
from core.aggregator import determine_majority_vote

app = typer.Typer(help="A Self-Consistency LLM Engine")
console = Console()

@app.command()
def ask(
    query: str = typer.Argument(..., help="The question or problem to solve"),
    samples: int = typer.Option(5, "--samples", "-s", help="Number of reasoning paths to generate")
):
    """
    Ask the engine a question. It will sample multiple reasoning paths and return the consensus.
    """
    # Create an async wrapper for Typer to execute
    async def run_async():
        with console.status(f"[bold cyan]Generating {samples} reasoning paths concurrently...", spinner="dots"):
            paths = await generate_reasoning_paths(query, samples)
            
        with console.status("[bold yellow]Aggregating consensus...", spinner="dots"):
            consensus, distribution, reasonings = determine_majority_vote(paths)
            
        # Display Results Beautifully
        console.print("\n")
        
        # Show the winning answer
        console.print(Panel.fit(
            f"[bold green]{consensus.upper()}[/bold green]",
            title="🎯 Majority Consensus",
            border_style="green"
        ))
        
        # Show the data distribution
        dist_text = Text()
        for ans, count in distribution.items():
            percentage = (count / samples) * 100
            dist_text.append(f"• '{ans}': {count}/{samples} ({percentage:.0f}%)\n")
            
        console.print(Panel(dist_text, title="📊 Vote Distribution", border_style="blue"))
        
        # Show one of the reasoning paths for transparency
        console.print(Panel(
            reasonings[0],
            title="🧠 Example Reasoning Path",
            border_style="dim"
        ))

    # Trigger the async event loop
    asyncio.run(run_async())

if __name__ == "__main__":
    app()