#!/usr/bin/env python3
"""
Test script to verify WebSocket functionality
"""

import asyncio
import websockets
import json

async def test_websocket():
    """Test WebSocket connection to the interview consumer"""
    
    # Test WebSocket connection
    uri = "ws://localhost:8001/ws/interview/test-session/candidate/"
    
    try:
        print(f"Connecting to {uri}...")
        async with websockets.connect(uri) as websocket:
            print("✅ WebSocket connection established!")
            
            # Send a test message
            test_message = {
                "type": "chat",
                "sender": "TestUser",
                "message": "Hello from test client!"
            }
            
            await websocket.send(json.dumps(test_message))
            print("✅ Test message sent!")
            
            # Wait for response
            try:
                response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                print(f"✅ Received response: {response}")
            except asyncio.TimeoutError:
                print("⚠️  No response received within 5 seconds")
                
    except Exception as e:
        print(f"❌ WebSocket connection failed: {e}")
        return False
    
    return True

async def test_interviewer_websocket():
    """Test WebSocket connection for interviewer"""
    
    uri = "ws://localhost:8001/ws/interview/test-session/interviewer/"
    
    try:
        print(f"Connecting to {uri}...")
        async with websockets.connect(uri) as websocket:
            print("✅ Interviewer WebSocket connection established!")
            
            # Send a test message
            test_message = {
                "type": "chat",
                "sender": "TestInterviewer",
                "message": "Hello from test interviewer!"
            }
            
            await websocket.send(json.dumps(test_message))
            print("✅ Test message sent!")
            
            # Wait for response
            try:
                response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                print(f"✅ Received response: {response}")
            except asyncio.TimeoutError:
                print("⚠️  No response received within 5 seconds")
                
    except Exception as e:
        print(f"❌ Interviewer WebSocket connection failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("Testing WebSocket functionality...")
    print("=" * 50)
    
    # Test candidate WebSocket
    print("\n1. Testing Candidate WebSocket:")
    candidate_result = asyncio.run(test_websocket())
    
    # Test interviewer WebSocket
    print("\n2. Testing Interviewer WebSocket:")
    interviewer_result = asyncio.run(test_interviewer_websocket())
    
    print("\n" + "=" * 50)
    if candidate_result and interviewer_result:
        print("✅ All WebSocket tests passed!")
    else:
        print("❌ Some WebSocket tests failed!")
    
    print("\nNote: Make sure Django server is running on localhost:8000")
    print("and Redis server is running on localhost:6379")
