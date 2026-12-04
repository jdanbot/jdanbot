from pathlib import Path

from msgspec import Struct, toml


class PyProject(Struct, frozen=True):
    class Project(Struct, frozen=True):
        version: str

    project: Project


pyproject = toml.decode(
    Path("pyproject.toml").read_text(),
    type=PyProject,
)

__version__ = pyproject.project.version
__all__ = [__version__]
