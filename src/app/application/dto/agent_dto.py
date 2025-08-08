from dataclasses import dataclass
from typing import Literal, List

Objective = Literal["suporte", "vendas", "uso_pessoal"]

@dataclass
class CreateAgentRequestDTO:
    agent_name: str
    objective: Objective
    company_name: str
    company_description: str
    allowed_topics: List[str]

@dataclass
class CreateAgentResponseDTO:
    id: str
    agent_name: str
    objective: Objective
    company_name: str
    company_description: str
    allowed_topics: List[str]
    created_at: str
    updated_at: str
