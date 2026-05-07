import click
import urllib.request

@click.command()
@click.argument("urls", nargs=-1, required=True)
@click.option("--timeout", default=5, help="Request timeout in seconds")
@click.option("--verbose", is_flag=True, help="Show detailed output")
def main(urls, timeout, verbose):
    """Check the health of a list of URLs."""
    for url in urls:
        if verbose:
            click.echo(f"Checking {url}...")
        try:
            with urllib.request.urlopen(url, timeout=timeout) as response:
                click.echo(f"{url}: {response.status}")
        except Exception as e:
            click.echo(f"{url}: {e}")

if __name__ == "__main__":
    main()