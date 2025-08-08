from pydantic import BaseModel, constr, Field
from typing import Literal, List
from datetime import datetime

Objective = Literal["suporte", "vendas", "uso_pessoal"]

class CreateAgentRequest(BaseModel):
    agent_name: constr(strip_whitespace=True, min_length=2, max_length=80)
    objective: Objective
    company_name: constr(strip_whitespace=True, min_length=2, max_length=120)
    company_description: constr(strip_whitespace=True, min_length=10, max_length=2000)
    allowed_topics: List[constr(strip_whitespace=True, min_length=2, max_length=60)] = Field(default_factory=list)

class AgentResponse(CreateAgentRequest):
    id: str
    created_at: datetime
    updated_at: datetime
