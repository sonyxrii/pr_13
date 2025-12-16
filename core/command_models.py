
from typing import List, Dict, Optional
from dataclasses import dataclass

@dataclass
class CommandArg:
    # Object representation of parsed terminal arguments
    command: str
    args: List[str]
    options: Dict[str, Optional[str]]
    raw_input: str