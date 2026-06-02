#!/usr/bin/env python3
"""
Main entry point to run all learning examples.

This script demonstrates all Python concepts from fundamentals to AI/ML.
Run it to verify your installation and see all examples.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from examples.run_all_examples import run_all_examples


if __name__ == "__main__":
    try:
        run_all_examples()
        print("\n✓ All examples completed successfully!")
        sys.exit(0)
    except KeyboardInterrupt:
        print("\n\n✓ Execution interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
