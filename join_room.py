"""
Generate a URL to join the room and talk to your agent
"""
from livekit import api
import os
from dotenv import load_dotenv

load_dotenv()

def create_join_url():
    # Your LiveKit credentials
    url = os.getenv("LIVEKIT_URL")
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    
    # Create room name
    room_name = "arabic-agent-test"
    
    print("="*60)
    print("🎙️ JOIN YOUR ARABIC VOICE AGENT")
    print("="*60)
    
    # Create participant token
    token = api.AccessToken(api_key, api_secret)
    token.with_identity("user-" + str(os.urandom(4).hex()))
    token.with_name("Test User")
    token.with_grants(
        api.VideoGrants(
            room_join=True,
            room=room_name,
        )
    )
    
    jwt = token.to_jwt()
    
    # Create join URLs
    https_url = url.replace("wss://", "https://").replace(":443", "")
    
    print(f"\n📍 Room Name: {room_name}")
    print(f"\n🌐 JOIN URLS (click any):\n")
    
    # Option 1: LiveKit Meet (easiest)
    meet_url = f"https://meet.livekit.io/custom?url={url}&token={jwt}"
    print(f"Option 1 (Recommended - LiveKit Meet):")
    print(f"{meet_url}\n")
    
    # Option 2: LiveKit Agents Playground
    playground_url = f"https://agents-playground.livekit.io/?url={url}&token={jwt}"
    print(f"Option 2 (Agents Playground):")
    print(f"{playground_url}\n")
    
    print("="*60)
    print("📋 INSTRUCTIONS:")
    print("="*60)
    print("1. Keep your agent running in the other terminal")
    print("2. Click one of the URLs above")
    print("3. Allow microphone access in browser")
    print("4. Click 'Connect' or 'Join'")
    print("5. Start speaking in Arabic!")
    print("\n6. Watch the agent terminal for responses")
    print("="*60)

if __name__ == "__main__":
    create_join_url()
