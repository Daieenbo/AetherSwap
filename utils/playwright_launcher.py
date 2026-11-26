"""Choose a Playwright Chromium binary.

Playwright normally uses its bundled Chromium downloaded by
`python -m playwright install chromium`.  When that download is unavailable
(for example an offline or restricted network), fall back to a locally
installed Chrome/Edge through Playwright's `channel` option.

Set `AETHERSWAP_BROWSER_CHANNEL` (for example `chrome` or `msedge`) to force a
specific channel.  An empty value keeps the automatic behaviour: bundled
Chromium first, then `chrome`.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Mapping, Optional

DEFAULT_CHANNEL = "chrome"


def bundled_chromium_available(playwright: Any) -> bool:
    try:
        executable = Path(str(playwright.chromium.executable_path))
    except Exception:
        return False
    return executable.exists()


def resolve_browser_channel(playwright: Any) -> str:
    override = (os.environ.get("AETHERSWAP_BROWSER_CHANNEL") or "").strip()
    if override:
        return override
    return "" if bundled_chromium_available(playwright) else DEFAULT_CHANNEL


def browser_launch_options(
    playwright: Any,
    options: Optional[Mapping[str, Any]] = None,
) -> dict[str, Any]:
    launch_options = dict(options or {})
    channel = resolve_browser_channel(playwright)
    if channel:
        launch_options["channel"] = channel
    return launch_options
