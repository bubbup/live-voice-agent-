"""
Test individual components before integration
"""

import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

async def test_stt():
    """Test STT initialization"""
    print("\n" + "="*60)
    print("TEST 1: STT (Egyptian Whisper)")
    print("="*60)
    
    try:
        from custom_stt import EgyptianWhisperSTT
        
        print("Initializing STT...")
        stt = EgyptianWhisperSTT()
        
        print("✅ STT initialized successfully!")
        print(f"   Model ready")
        
        return True
    except Exception as e:
        print(f"❌ STT test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

async def test_groq():
    """Test Groq API connection"""
    print("\n" + "="*60)
    print("TEST 2: Groq API (LLM)")
    print("="*60)
    
    try:
        import aiohttp
        
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            print("❌ GROQ_API_KEY not found in .env")
            return False
        
        print(f"API Key found: {api_key[:20]}...")
        
        # Test API call using direct HTTP (not LiveKit wrapper)
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "system", "content": "أنت مساعد ذكي"},
                {"role": "user", "content": "قل مرحبا"}
            ],
            "max_tokens": 50
        }
        
        print("Sending test request to Groq...")
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, json=data) as response:
                if response.status == 200:
                    result = await response.json()
                    response_text = result['choices'][0]['message']['content']
                    print(f"✅ Groq API working!")
                    print(f"   Response: {response_text}")
                    return True
                else:
                    error = await response.text()
                    print(f"❌ Groq API error ({response.status}): {error}")
                    return False
                    
    except Exception as e:
        print(f"❌ Groq test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

async def test_livekit():
    """Test LiveKit credentials"""
    print("\n" + "="*60)
    print("TEST 3: LiveKit Credentials")
    print("="*60)
    
    try:
        url = os.getenv("LIVEKIT_URL")
        api_key = os.getenv("LIVEKIT_API_KEY")
        api_secret = os.getenv("LIVEKIT_API_SECRET")
        
        if not all([url, api_key, api_secret]):
            print("❌ LiveKit credentials missing in .env")
            return False
        
        print(f"✅ LiveKit credentials found!")
        print(f"   URL: {url}")
        print(f"   API Key: {api_key[:15]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ LiveKit test failed: {e}")
        return False

async def main():
    print("\n🧪 Component Testing Suite")
    print("="*60)
    
    results = []
    
    # Test 1: STT
    results.append(await test_stt())
    
    # Test 2: Groq API
    results.append(await test_groq())
    
    # Test 3: LiveKit
    results.append(await test_livekit())
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"STT:     {'✅ PASS' if results[0] else '❌ FAIL'}")
    print(f"Groq:    {'✅ PASS' if results[1] else '❌ FAIL'}")
    print(f"LiveKit: {'✅ PASS' if results[2] else '❌ FAIL'}")
    print("="*60)
    
    if all(results):
        print("\n🎉 All tests passed! Ready to build agent.")
    else:
        print("\n⚠️ Some tests failed. Fix issues before continuing.")

if __name__ == "__main__":
    asyncio.run(main())
