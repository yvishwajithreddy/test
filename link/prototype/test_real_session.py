#!/usr/bin/env python3
"""
Test WebSocket connection with the real session ID from the browser
"""

import asyncio
import websockets
import json

async def test_real_session():
    """Test WebSocket connection with the real session ID"""
    
    # Use the exact session ID from the browser
    session_id = "3d6294dd-fcd0-4722-a93d-f512ab451eeb"
    
    print(f"🧪 Testing WebSocket with real session ID: {session_id}")
    print("=" * 60)
    
    # Test candidate connection
    candidate_uri = f"ws://127.0.0.1:8001/ws/interview/{session_id}/candidate/"
    print(f"\n1. Testing Candidate WebSocket:")
    print(f"   URL: {candidate_uri}")
    
    try:
        async with websockets.connect(candidate_uri) as websocket:
            print("   ✅ WebSocket connection established!")
            
            # Send a test message
            test_message = {
                "type": "chat",
                "sender": "TestCandidate",
                "message": "Hello from test candidate!"
            }
            
            await websocket.send(json.dumps(test_message))
            print("   ✅ Test message sent!")
            
            # Wait for response
            try:
                response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                print(f"   ✅ Received response: {response}")
            except asyncio.TimeoutError:
                print("   ⚠️  No response received within 5 seconds")
                
    except Exception as e:
        print(f"   ❌ WebSocket connection failed: {e}")
        return False
    
    # Test interviewer connection
    interviewer_uri = f"ws://127.0.0.1:8001/ws/interview/{session_id}/interviewer/"
    print(f"\n2. Testing Interviewer WebSocket:")
    print(f"   URL: {interviewer_uri}")
    
    try:
        async with websockets.connect(interviewer_uri) as websocket:
            print("   ✅ WebSocket connection established!")
            
            # Send a test message
            test_message = {
                "type": "chat",
                "sender": "TestInterviewer",
                "message": "Hello from test interviewer!"
            }
            
            await websocket.send(json.dumps(test_message))
            print("   ✅ Test message sent!")
            
            # Wait for response
            try:
                response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                print(f"   ✅ Received response: {response}")
            except asyncio.TimeoutError:
                print("   ⚠️  No response received within 5 seconds")
                
    except Exception as e:
        print(f"   ❌ WebSocket connection failed: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("✅ All WebSocket tests with real session ID passed!")
    return True

if __name__ == "__main__":
    asyncio.run(test_real_session())
