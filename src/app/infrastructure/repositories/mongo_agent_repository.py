from typing import Optional
from uuid import UUID
from app.domain.entities.agent import Agent
from app.domain.repositories.agent_repository import AgentRepository
from app.infrastructure.db.mongo import get_db

def _to_doc(a: Agent) -> dict:
    return {
        "_id": str(a.id),
        "agent_name": a.agent_name,
        "objective": a.objective,
        "company_name": a.company_name,
        "company_description": a.company_description,
        "allowed_topics": a.allowed_topics,
        "created_at": a.created_at,
        "updated_at": a.updated_at,
    }

def _from_doc(d: dict) -> Agent:
    return Agent(
        id=UUID(d["_id"]),
        agent_name=d["agent_name"],
        objective=d["objective"],
        company_name=d["company_name"],
        company_description=d["company_description"],
        allowed_topics=list(d.get("allowed_topics", [])),
        created_at=d.get("created_at"),
        updated_at=d.get("updated_at"),
    )

class MongoAgentRepository(AgentRepository):
    def __init__(self) -> None:
        self.col = get_db().agents

    async def find_by_name_and_company(self, agent_name: str, company_name: str) -> Optional[Agent]:
        doc = await self.col.find_one({"agent_name": agent_name, "company_name": company_name})
        return _from_doc(doc) if doc else None

    async def insert(self, agent: Agent) -> Agent:
        await self.col.insert_one(_to_doc(agent))
        return agent
