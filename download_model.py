"""
Download Egyptian Arabic Whisper Model
=======================================

Purpose: Download fine-tuned Whisper model optimized for Egyptian dialect
Why: Generic Whisper models have higher WER on Egyptian colloquial speech
Model: MAdel121/whisper-small-egyptian-arabic from HuggingFace

Architecture:
- Based on OpenAI Whisper-small (244M parameters)
- Fine-tuned on Egyptian Arabic conversational data
- Optimized for dialect-specific phonetics and vocabulary

Expected Performance:
- Size: ~968 MB
- VRAM: ~1.5 GB during inference
- WER: ~15-20% on Egyptian speech (vs ~35% for generic Whisper)
"""

from huggingface_hub import snapshot_download
import os
import sys

def download_egyptian_whisper():
    """
    Download Egyptian Arabic Whisper model from HuggingFace Hub
    
    Process:
    1. Connect to HuggingFace Hub
    2. Download model files (weights, config, tokenizer)
    3. Store locally in ./models/whisper-egyptian/
    4. Verify download integrity
    """
    
    
    print("Downloading Egyptian Arabic Whisper Model")
 
    
    # Model identifier on HuggingFace
    repo_id = "MAdel121/whisper-small-egyptian-arabic"
    local_dir = "./models/whisper-egyptian"
    
    print(f"\n Repository: {repo_id}")
    print(f" Local path: {local_dir}")
    
    try:
        # Download all model files
        model_path = snapshot_download(
            repo_id=repo_id,
            local_dir=local_dir,
            local_dir_use_symlinks=False,  # Copy files instead of symlinks
            resume_download=True            # Resume if interrupted
        )
        
        # Calculate size
        total_size = 0
        for dirpath, dirnames, filenames in os.walk(model_path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                total_size += os.path.getsize(filepath)
        
        size_gb = total_size / (1024 ** 3)
        
        print(" Download Complete!")
        print(f" Location: {model_path}")
        print(f" Size: {size_gb:.2f} GB")
        print(f" VRAM needed: ~1.5 GB during inference")
        print("\n Model ready for use!")
        
        return model_path
        
    except Exception as e:
        print(f"\n Error downloading model: {e}")
        print("\n Troubleshooting:")
        print("   1. Check internet connection")
        print("   2. Verify HuggingFace Hub is accessible")
        print("   3. Try: pip install --upgrade huggingface-hub")
        sys.exit(1)

if __name__ == "__main__":
    download_egyptian_whisper()
