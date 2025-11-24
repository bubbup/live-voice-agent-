"""
Custom Egyptian Arabic STT Plugin for LiveKit
==============================================

Purpose: Integrate local Whisper model into LiveKit's agent framework
Why: LiveKit's built-in STT plugins don't support Egyptian-specific models
Architecture: Implements LiveKit's STT abstract base class

Flow:
    Audio Buffer → NumPy Array → Whisper Model → Transcription → SpeechEvent
"""

"""
Custom Egyptian Arabic STT Plugin for LiveKit
"""

"""
Custom Egyptian Arabic STT Plugin for LiveKit
Using Transformers Whisper Model (Local)
"""

"""
Custom Egyptian Arabic STT Plugin for LiveKit
Using Transformers Whisper Model (Local)
"""

import asyncio
import logging
import numpy as np
import torch
import os
from typing import Optional
from dataclasses import dataclass

from livekit.agents import stt, utils

logger = logging.getLogger(__name__)

@dataclass
class WhisperConfig:
    """Configuration for Whisper model inference"""
    model_path: str = "./models/whisper-egyptian"  # YOUR LOCAL MODEL
    language: str = "ar"
    task: str = "transcribe"


class EgyptianWhisperSTT(stt.STT):
    """
    Custom STT using Egyptian Arabic Whisper model from LOCAL files
    """
    
    def __init__(self, config: Optional[WhisperConfig] = None):
        super().__init__(
            capabilities=stt.STTCapabilities(streaming=False, interim_results=False)
        )
        
        self.config = config or WhisperConfig()
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self._whisper_model = None
        self.processor = None
        self.sample_rate = 16000
        
        logger.info(f"Loading model from: {self.config.model_path}")
        logger.info(f"Device: {self.device}")
        
        # Check if local model exists
        if os.path.exists(self.config.model_path):
            self._load_local_transformers_model()
        else:
            logger.warning(f"Local model not found at {self.config.model_path}")
            self._load_builtin_whisper()
    
    def _load_local_transformers_model(self):
        """Load the local downloaded model using transformers"""
        try:
            from transformers import WhisperProcessor, WhisperForConditionalGeneration
            
            logger.info("Loading processor from local files...")
            self.processor = WhisperProcessor.from_pretrained(
                self.config.model_path,
                local_files_only=True
            )
            
            logger.info("Loading model weights from local files...")
            self._whisper_model = WhisperForConditionalGeneration.from_pretrained(
                self.config.model_path,
                local_files_only=True
            ).to(self.device)
            
            self._whisper_model.eval()
            
            # Suppress those annoying warnings
            self._whisper_model.generation_config.forced_decoder_ids = None
            
            logger.info("✅ Egyptian Whisper model loaded from local files")
            
        except Exception as e:
            logger.error(f"Failed to load local model: {e}")
            logger.warning("Falling back to built-in Whisper")
            self._load_builtin_whisper()
    
    def _load_builtin_whisper(self):
        """Fallback: load built-in Whisper"""
        try:
            import whisper
            logger.info("Loading built-in Whisper 'small' model...")
            self._whisper_model = whisper.load_model("small", device=self.device)
            self.processor = None
            logger.info("✅ Built-in Whisper 'small' loaded (generic Arabic)")
        except Exception as e:
            logger.error(f"Failed to load any model: {e}")
            raise
    
    async def _recognize_impl(
        self,
        buffer: utils.AudioBuffer,
        *,
        language: Optional[str] = None,
        conn_options: Optional[any] = None
    ) -> stt.SpeechEvent:
        """Convert audio to text"""
        
        if not language or language == "NOT_GIVEN":
            language = "ar"
        
        # Convert audio
        audio_data = np.frombuffer(buffer.data, dtype=np.int16)
        audio_float = audio_data.astype(np.float32) / 32768.0
        
        # Transcribe in thread pool
        loop = asyncio.get_event_loop()
        
        try:
            text = await loop.run_in_executor(
                None,
                self._transcribe_sync,
                audio_float
            )
            
            if not text or not text.strip():
                return stt.SpeechEvent(
                    type=stt.SpeechEventType.INTERIM_TRANSCRIPT,
                    alternatives=[]
                )
            
            logger.info(f"📝 Transcribed: {text}")
            
            return stt.SpeechEvent(
                type=stt.SpeechEventType.FINAL_TRANSCRIPT,
                alternatives=[
                    stt.SpeechData(
                        text=text.strip(),
                        language=language or "ar",
                        confidence=0.9
                    )
                ]
            )
            
        except Exception as e:
            logger.error(f"❌ Transcription error: {e}")
            return stt.SpeechEvent(
                type=stt.SpeechEventType.FINAL_TRANSCRIPT,
                alternatives=[]
            )
    
    def _transcribe_sync(self, audio: np.ndarray) -> str:
        """Synchronous transcription"""
        
        if self.processor:
            # Using Transformers (local Egyptian model)
            inputs = self.processor(
                audio,
                sampling_rate=self.sample_rate,
                return_tensors="pt"
            ).to(self.device)
            
            with torch.no_grad():
                # Force Arabic language and transcribe task
                predicted_ids = self._whisper_model.generate(
                    inputs.input_features,
                    forced_decoder_ids=self.processor.get_decoder_prompt_ids(
                        language="ar",
                        task="transcribe"
                    )
                )
            
            transcription = self.processor.batch_decode(
                predicted_ids,
                skip_special_tokens=True
            )[0]
            
            return transcription
        else:
            # Using built-in Whisper
            result = self._whisper_model.transcribe(
                audio,
                language="ar",
                task="transcribe"
            )
            return result["text"]


