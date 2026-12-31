#!/usr/bin/env python3
"""Entry point used by the hooks and by people."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent_bearing.cli import main  # noqa: E402

sys.exit(main())
