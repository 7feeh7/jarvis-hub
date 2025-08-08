from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal, List, Optional
from uuid import UUID, uuid4

Objective = Literal["suporte", "vendas", "uso_pessoal"]

@dataclass
class Agent:
    id: UUID = field(default_factory=uuid4)
    agent_name: str = ""
    objective: Objective = "uso_pessoal"
    company_name: str = ""
    company_description: str = ""
    allowed_topics: List[str] = field(default_factory=list)
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
