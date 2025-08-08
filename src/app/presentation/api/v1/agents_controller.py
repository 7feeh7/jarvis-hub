from fastapi import APIRouter, HTTPException, status
from app.presentation.api.v1.schemas import CreateAgentRequest, AgentResponse
from app.application.dto.agent_dto import CreateAgentRequestDTO
from app.application.use_cases.create_agent import CreateAgentUseCase
from app.infrastructure.repositories.mongo_agent_repository import MongoAgentRepository

router = APIRouter(prefix="/agents", tags=["Agents"])

@router.post("", response_model=AgentResponse, status_code=status.HTTP_201_CREATED)
async def create_agent(req: CreateAgentRequest):
    use_case = CreateAgentUseCase(MongoAgentRepository())
    try:
        out = await use_case.execute(CreateAgentRequestDTO(**req.model_dump()))
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))
    return AgentResponse(**out.__dict__)
