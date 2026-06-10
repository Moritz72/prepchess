from pathlib import Path

from dotenv import load_dotenv

DATA_DIRECTORY = Path(__file__).parent / "data"

load_dotenv(DATA_DIRECTORY / "test.env")

from tests.fixtures import *  # noqa: E402, F403
