
from dataclasses import dataclass
from typing import List

@dataclass
class FileNode:
    name: str
    is_directory: bool
    size: int = 0
    content: str = ""

@dataclass
class DirectoryState:
    path: str
    nodes: List[FileNode]
    cursor_index: int = 0