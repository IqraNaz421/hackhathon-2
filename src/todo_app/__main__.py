"""Main entry point for the CLI Todo Application."""

from .cli import TodoCLI


def main():
    """Main entry point function."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()