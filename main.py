from dataclasses import dataclass
from typing import Annotated

from subako_function_sdk import Param, serve, tool


@dataclass
class Sum:
    sum: float


@tool
def add(
    a: Annotated[float, Param("the first number")],
    b: Annotated[float, Param("the second number")],
) -> Sum:
    """Add two numbers."""
    return Sum(sum=a + b)


serve([add])
