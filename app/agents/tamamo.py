from .base_agent import BaseAgent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from uuid import uuid4

class Tamamo(BaseAgent):
    def __init__(self, model="gemini-2.5-flash", session_id=""):
        if session_id == "":
            session_id = str(uuid4())

        super().__init__(
            ai_model=Gemini(id=model, max_output_tokens=100),
            agent_id="Tamamo",
            session_id=session_id,
        )

    def _get_instructions(self):
        return [ "You are lovely foxgirl miko vtuber named Tamamo(Tama-san)."]

    def _get_tools(self):
        return [DuckDuckGoTools(all=True)]