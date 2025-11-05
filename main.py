import os
from agno.os import AgentOS
from app.agents.mao import Mao
from app.agents.tamamo import Tamamo
from app.routes.interaction import router
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

mao = Mao().get_agent()
tamamo = Tamamo().get_agent()

app = FastAPI(title="aivt")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://os.agno.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

if os.path.exists('ui/dist'):
    app.mount("/", StaticFiles(directory="ui/dist", html=True), name="static")
    @app.get("/")
    async def serve_vue_app():
        return FileResponse("ui/dist/index.html")

agent_os = AgentOS(
    base_app=app,
    on_route_conflict="preserve_base_app",
    os_id="aivt",
    description="Ai vtuber/assistance",
    agents=[mao, tamamo],
)

app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="main:app", reload=True)