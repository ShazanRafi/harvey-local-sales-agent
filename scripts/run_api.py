import uvicorn
import sys
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    host = "0.0.0.0"
    port = int(os.environ.get("PORT", 8000))

    uvicorn.run(
        "backend.app:app",
        host=host,
        port=port
    )

if __name__ == "__main__":
    main()
