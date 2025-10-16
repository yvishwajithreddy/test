#!/usr/bin/env python3
"""
Start Django ASGI Server for WebSocket Support
This script starts Django in ASGI mode to enable WebSocket functionality
"""

import os
import sys
import subprocess
import time

def start_asgi_server():
    """Start Django ASGI server using Daphne"""
    print("🚀 Starting Django ASGI Server for WebSocket Support")
    print("=" * 60)
    
    # Check if Redis is running
    print("🔍 Checking Redis server...")
    try:
        import redis
        r = redis.Redis(host='127.0.0.1', port=6379)
        r.ping()
        print("✅ Redis server is running")
    except Exception as e:
        print(f"❌ Redis server is not running: {e}")
        print("Please start Redis server first:")
        print("  .\\redis-server.exe redis.windows.conf")
        return False
    
    print("\n🔄 Starting Django ASGI server...")
    print("This will enable WebSocket support for live interviews")
    print("\n📱 Access URLs:")
    print("  • Interviewer: http://127.0.0.1:8000/interviewer/?session_id=test123")
    print("  • Candidate: http://127.0.0.1:8000/candidate-interview/?token=test123")
    print("\n🌐 WebSocket endpoints:")
    print("  • Interviewer: ws://127.0.0.1:8000/ws/interview/{session_id}/interviewer/")
    print("  • Candidate: ws://127.0.0.1:8000/ws/interview/{session_id}/candidate/")
    print("\n⏹️  Press Ctrl+C to stop the server")
    print("=" * 60)
    
    try:
        # Start Daphne ASGI server
        cmd = [
            "daphne", 
            "-p", "8000", 
            "-b", "0.0.0.0",
            "employer_project.asgi:application"
        ]
        
        print(f"Running: {' '.join(cmd)}")
        subprocess.run(cmd)
        
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        return False
    
    return True

if __name__ == "__main__":
    start_asgi_server()
