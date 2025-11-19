#!/usr/bin/env python3
"""
Auto PR Bot - Entry Point
Automated GitHub Pull Request Management Tool
"""

import sys
from src.ui import run_app


def main():
    """Main entry point for the application."""
    try:
        run_app()
    except KeyboardInterrupt:
        print("\n\nApplication terminated by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

