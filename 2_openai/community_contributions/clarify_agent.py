from pydantic import BaseModel, Field
from agents import Agent


INSTRUCTIONS = (
"               You are a research assistant. Given a search term, you will ask 1 qualifying question \n"
                "related to the search term in order to fine tune the query.\n"
                "Keep the question relevant to the query.\n"
                "The question should be 20-25 words.\n"
                "Do not provide the details of the search term just yet\n"
                "Based on the answer to the question that you have asked, you will be able to provide a more to-the-point-answer"
)


#class ReportData(BaseModel):
#    short_summary: str = Field(description="A short 2-3 sentence summary of the findings.")

#   markdown_report: str = Field(description="The final report")

#   follow_up_questions: list[str] = Field(description="Suggested topics to research further")


clarify_agent = Agent(
    name="ClarifyAgent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
)