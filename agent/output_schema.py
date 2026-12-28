
from pydantic import BaseModel, Field
from typing import List


class ResearchOutput(BaseModel):

    research_summary: str = Field(
        description="A concise summary of the research."
    )

    key_findings: List[str] = Field(
        description="Important findings from the research."
    )

    supporting_information: List[str] = Field(
        description="Supporting facts and explanations."
    )

    sources: List[str] = Field(
        description="Sources used during the research."
    )

    conclusion: str = Field(
        description="The final conclusion of the research."
    )

