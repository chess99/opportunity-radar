"""Run the repository's deterministic Opportunity Radar helper."""

from __future__ import annotations

import sys
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPOSITORY_ROOT / "src"))

from opportunity_radar.cli import main  # noqa: E402


raise SystemExit(main())
