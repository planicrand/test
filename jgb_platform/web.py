from __future__ import annotations

import tempfile
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

DEFAULT_USER_AGENT = "jgb-platform/0.1"


def fetch_csv(url: str, dest_dir: Path | None = None, filename: str | None = None) -> Path:
    """Download a CSV file from the web and save it locally.

    Args:
        url: HTTP(S) URL pointing to a CSV file.
        dest_dir: Optional directory for storing the downloaded file. Defaults to the
            system temporary directory.
        filename: Optional filename to use for the downloaded file.

    Returns:
        Path to the downloaded CSV file.

    Raises:
        URLError: When the URL cannot be reached.
        HTTPError: When the server returns an unsuccessful response code.
    """

    destination_dir = Path(dest_dir) if dest_dir else Path(tempfile.gettempdir()) / "jgb_platform"
    destination_dir.mkdir(parents=True, exist_ok=True)

    resolved_name = filename or Path(url).name or "data.csv"
    target = destination_dir / resolved_name

    request = Request(url, headers={"User-Agent": DEFAULT_USER_AGENT})
    with urlopen(request) as response:
        if response.status >= 400:
            raise HTTPError(url, response.status, "Failed to fetch CSV", hdrs=response.headers, fp=None)
        target.write_bytes(response.read())

    return target
