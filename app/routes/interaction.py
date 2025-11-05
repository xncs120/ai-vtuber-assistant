import base64
from app.core.facades.tts_client import TTSClient
from app.core.facades.rvc_patched import RVCPatched
from datetime import datetime
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from pydantic import BaseModel

router = APIRouter(prefix="/interaction", tags=["Interaction"])

class CommRequest(BaseModel):
    agent_id: str
    session_id: str
    message: str

@router.post("/speak")
async def post_speak(request: CommRequest):
    now = datetime.now()
    timestamp = now.strftime("%Y%m%d%H%M%S")
    audio_b64 = ""

    agent = None
    tts = TTSClient("en")
    rvc = RVCPatched(request.agent_id)

    if (request.agent_id == "Mao"):
        from app.agents.mao import Mao
        agent = Mao(session_id=request.session_id).get_agent()
    elif (request.agent_id == "Tamamo"):
        from app.agents.tamamo import Tamamo
        agent = Tamamo(session_id=request.session_id).get_agent()

    response = agent.run(input=request.message)

    if response.content != "":
        generated_speech_filepath = tts.generate_speech(response.content, timestamp)
        cloned_voice_filepath = rvc.clone_speech(generated_speech_filepath, timestamp)

        with open(cloned_voice_filepath, "rb") as f:
            audio_bytes = f.read()

        audio_b64 = base64.b64encode(audio_bytes).decode("utf-8")

    return JSONResponse(content={
        "role": "assistant",
        "content": response.content,
        "created_at": timestamp,
        "audio_base64": audio_b64
    })
