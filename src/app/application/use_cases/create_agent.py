from datetime import datetime, timezone
from app.domain.entities.agent import Agent
from app.domain.repositories.agent_repository import AgentRepository
from app.application.dto.agent_dto import CreateAgentRequestDTO, CreateAgentResponseDTO

class CreateAgentUseCase:
    def __init__(self, repo: AgentRepository):
        self.repo = repo

    async def execute(self, dto: CreateAgentRequestDTO) -> CreateAgentResponseDTO:
        if await self.repo.find_by_name_and_company(dto.agent_name, dto.company_name):
            raise ValueError("Agent already exists for this company")

        now = datetime.now(timezone.utc).replace(tzinfo=None)
        agent = Agent(
            agent_name=dto.agent_name,
            objective=dto.objective,
            company_name=dto.company_name,
            company_description=dto.company_description,
            allowed_topics=dto.allowed_topics,
            created_at=now,
            updated_at=now,
        )
        saved = await self.repo.insert(agent)

        return CreateAgentResponseDTO(
            id=str(saved.id),
            agent_name=saved.agent_name,
            objective=saved.objective,
            company_name=saved.company_name,
            company_description=saved.company_description,
            allowed_topics=saved.allowed_topics,
            created_at=saved.created_at.isoformat(),
            updated_at=saved.updated_at.isoformat(),
        )
