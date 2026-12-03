"""Read, write and delete files in the local workspace."""

from pathlib import Path
from tempfile import NamedTemporaryFile


class FileStore:
    """Manage file contents relative to the workspace root."""

    def __init__(self, root: Path) -> None:
        """Set the root used to resolve stored relative paths."""
        self.root = root

    def read(self, relative_path: str) -> bytes:
        """Read the bytes stored at a relative path."""
        return (self.root / relative_path).read_bytes()

    def write(self, relative_path: str, content: bytes) -> None:
        """Write through a temporary file and replace the destination."""
        target = self.root / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)

        with NamedTemporaryFile(dir=target.parent, delete=False) as temporary:
            temporary_path = Path(temporary.name)
            try:
                temporary.write(content)
                temporary.close()
                temporary_path.replace(target)
            finally:
                temporary_path.unlink(missing_ok=True)

    def delete(self, relative_path: str) -> None:
        """Delete a stored file if it exists."""
        (self.root / relative_path).unlink(missing_ok=True)
