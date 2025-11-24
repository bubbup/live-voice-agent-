# """
# Arabic Voice Agent - COMPLETE WORKING VERSION
# """

# import asyncio
# import logging
# import os
# import json
# from datetime import datetime
# from typing import List, Dict, Optional
# from dotenv import load_dotenv

# from livekit import agents, rtc
# from livekit.agents import (
#     AutoSubscribe,
#     JobContext,
#     WorkerOptions,
#     cli,
#     ChatContext,
# )
# from livekit.plugins import openai, silero, elevenlabs
# import aiohttp

# # Import our custom Egyptian STT
# from custom_stt import EgyptianWhisperSTT

# load_dotenv()

# logging.basicConfig(
#     level=logging.INFO,
#     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
# )
# logger = logging.getLogger("arabic-voice-agent")


# async def entrypoint(ctx: JobContext):
#     """Main agent entry point"""
    
#     logger.info(f"🎯 Agent dispatched to room: {ctx.room.name}")
    
#     await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
#     logger.info("📡 Connected to room")
    
#     logger.info("🚀 Initializing components...")
    
#     # STT: Egyptian Whisper
#     logger.info("Loading STT (Egyptian Whisper)...")
#     stt_engine = EgyptianWhisperSTT()
    
#     # VAD: Silero
#     logger.info("Loading VAD (Silero)...")
#     vad = silero.VAD.load()
    
#     # TTS: ElevenLabs
#     logger.info("Loading TTS (ElevenLabs)...")
#     tts_engine = elevenlabs.TTS(
#         api_key=os.getenv("ELEVENLABS_API_KEY"),
#         voice_id="21m00Tcm4TlvDq8ikWAM",
#         model="eleven_multilingual_v2",
#         language="ar",
#     )
    
#     # LLM: Groq (via OpenAI plugin)
#     logger.info("Loading LLM (Groq)...")
#     groq_api_key = os.getenv("GROQ_API_KEY")
    
#     llm_client = openai.LLM(
#         model="llama-3.3-70b-versatile",
#         api_key=groq_api_key,
#         base_url="https://api.groq.com/openai/v1",
#     )
    
#     logger.info("✅ All components loaded")
    
#     # Initial chat context with Egyptian Arabic system prompt
#     initial_ctx = ChatContext(
#         messages=[
#             {
#                 "role": "system",
#                 "content": """[translate:أنت مساعد صوتي ذكي اسمه "ساعد" بتتكلم مصري طبيعي.

# شخصيتك:
# - ودود ومفيد ومحترم
# - بتتكلم بلهجة مصرية عادية (مش فصحى)
# - ردودك مختصرة وواضحة (محادثة صوتية)

# أمثلة:
# - المستخدم: "إزيك؟"
#   أنت: "الحمد لله كويس. حضرتك عايز مساعدة في إيه؟"

# - المستخدم: "عايز أعرف عن الذكاء الاصطناعي"
#   أنت: "الذكاء الاصطناعي ده تقنية بتخلي الكمبيوتر يتعلم ويفكر. حابب تعرف حاجة معينة؟"

# - المستخدم: "شكراً"
#   أنت: "العفو، أي خدمة!"

# قواعد:
# - خلي ردك قصير (2-3 جمل maximum)
# - لو متعرفش حاجة، قول "معلش، أنا مش متأكد"
# - متطولش في الشرح]"""
#             }
#         ]
#     )
    
#     # Create voice agent
#     from livekit.agents import voice
    
#     assistant = voice.Agent(
#         vad=vad,
#         stt=stt_engine,
#         llm=llm_client,
#         tts=tts_engine,
#         chat_ctx=initial_ctx,
#     )
    
#     assistant.start(ctx.room)
    
#     logger.info("🎙️ Agent started and listening...")
    
#     # Say welcome message
#     await assistant.say("[translate:أهلاً! أنا ساعد، المساعد الصوتي. أقدر أساعدك إزاي؟]")
    
#     logger.info("✅ Agent ready for conversation")


# if __name__ == "__main__":
#     logger.info("="*60)
#     logger.info("🚀 ARABIC VOICE AGENT WITH TTS")
#     logger.info("="*60)
    
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))


############ Simpler version ##############

"""
Arabic Voice Agent - WORKING VERSION
"""

import logging
import os
from dotenv import load_dotenv

from livekit.agents import (
    AutoSubscribe,
    JobContext,
    WorkerOptions,
    cli,
    voice,
)
from livekit.plugins import openai, silero, elevenlabs

from custom_stt import EgyptianWhisperSTT

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("arabic-voice-agent")


async def entrypoint(ctx: JobContext):
    """Main agent entry point"""
    
    logger.info(f" Agent dispatched to room: {ctx.room.name}")
    
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
    logger.info(" Connected to room")
    
    logger.info(" Initializing components...")
    
    # STT: Egyptian Whisper
    stt_engine = EgyptianWhisperSTT()
    
    # VAD: Silero
    vad_engine = silero.VAD.load()
    
    # TTS: ElevenLabs
    tts_engine = elevenlabs.TTS(
        api_key=os.getenv("ELEVENLABS_API_KEY"),
        voice_id="21m00Tcm4TlvDq8ikWAM",
        model="eleven_multilingual_v2",
        language="ar",
    )
    
    # LLM: Groq
    llm_client = openai.LLM(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        base_url="https://api.groq.com/openai/v1",
    )
    
    logger.info(" All components loaded")
    
    # Create Agent
    agent = voice.Agent(
        instructions="""أنت مساعد صوتي ذكي اسمه "ساعد" بتتكلم مصري طبيعي.
بتتكلم بلهجة مصرية عادية (مش فصحى).
ردودك مختصرة وواضحة (2-3 جمل maximum).""",
        stt=stt_engine,
        vad=vad_engine,
        llm=llm_client,
        tts=tts_engine,
    )
    
    # Create AgentSession
    session = voice.AgentSession(
        stt=stt_engine,
        vad=vad_engine,
        llm=llm_client,
        tts=tts_engine,
    )
    
    # Start session - agent is positional, room is keyword
    await session.start(agent, room=ctx.room)
    
    logger.info(" Agent started and listening...")
    
    # Say welcome message
    await session.say("المجموعة الشمسية هي نظام كوكبي يتكون من الشمس وجميع الأجرام التي تدور حولها، مثل الكواكب والأقمار والكويكبات والمذنبات. تتكون الكواكب الثمانية من: عطارد، الزهرة، الأرض؟")
    
    logger.info(" Agent ready for conversation")


if __name__ == "__main__":
    logger.info(" ARABIC VOICE AGENT")
    
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
