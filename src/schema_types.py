from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

class StatusEnum(str, Enum):
    IR = "Injury Reserve"
    QUESTIONABLE = "Questionable"
    OUT = "Out"


class BaseInjuryReport(BaseModel):
    name: Optional[str] = Field(..., description="Name of the NFL athlete who is injured")
    injury: Optional[str] = Field(..., description="Name of the injury")
    team: Optional[str] = Field(..., description="team which the player belongs")
    status: Optional[StatusEnum] = Field(..., description="status of the injure, i.e. Questionable, Injury Reserve, etc.")

class AllInjuries(BaseModel):
    injuries: list[BaseInjuryReport] = Field(..., description="list of all injuries")

