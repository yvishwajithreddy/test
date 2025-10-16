#!/usr/bin/env python3
"""
Startup script for the Live Interview System
This script helps start Redis server and Django application
"""

import os
import sys
import subprocess
import time
import signal
import platform

def check_redis_installed():
    """Check if Redis is available"""
    try:
        if platform.system() == "Windows":
            result = subprocess.run(['redis-server.exe', '--version'], 
                                  capture_output=True, text=True, timeout=5)
        else:
            result = subprocess.run(['redis-server', '--version'], 
                                  capture_output=True, text=True, timeout=5)
        return True
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return False

def start_redis():
    """Start Redis server"""
    print("🔄 Starting Redis server...")
    
    try:
        if platform.system() == "Windows":
            # Check if redis.windows.conf exists
            if os.path.exists("redis.windows.conf"):
                redis_process = subprocess.Popen(
                    ["redis-server.exe", "redis.windows.conf"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE
                )
            else:
                redis_process = subprocess.Popen(
                    ["redis-server.exe"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE
                )
        else:
            redis_process = subprocess.Popen(
                ["redis-server"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
        
        # Wait a bit for Redis to start
        time.sleep(3)
        
        # Check if Redis is running
        try:
            import redis
            r = redis.Redis(host='localhost', port=6379, db=0)
            r.ping()
            print("✅ Redis server started successfully!")
            return redis_process
        except Exception as e:
            print(f"❌ Redis server failed to start: {e}")
            redis_process.terminate()
            return None
            
    except Exception as e:
        print(f"❌ Failed to start Redis: {e}")
        return None

def start_django():
    """Start Django development server"""
    print("🔄 Starting Django server...")
    
    try:
        django_process = subprocess.Popen(
            ["python", "manage.py", "runserver"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Wait a bit for Django to start
        time.sleep(5)
        
        # Check if Django is running
        try:
            import requests
            response = requests.get("http://localhost:8000/", timeout=5)
            if response.status_code == 200:
                print("✅ Django server started successfully!")
                return django_process
            else:
                print(f"⚠️  Django server responded with status: {response.status_code}")
                return django_process
        except ImportError:
            print("⚠️  requests library not available, assuming Django is running")
            return django_process
        except Exception as e:
            print(f"⚠️  Django server check failed: {e}")
            return django_process
            
    except Exception as e:
        print(f"❌ Failed to start Django: {e}")
        return None

def check_dependencies():
    """Check if required Python packages are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        'django',
        'channels',
        'channels_redis',
        'redis'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - NOT INSTALLED")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Please install them using: pip install -r requirements.txt")
        return False
    
    print("✅ All required packages are installed!")
    return True

def signal_handler(signum, frame):
    """Handle Ctrl+C to gracefully shutdown"""
    print("\n🛑 Shutting down servers...")
    if 'redis_process' in globals() and redis_process:
        redis_process.terminate()
        print("✅ Redis server stopped")
    if 'django_process' in globals() and django_process:
        django_process.terminate()
        print("✅ Django server stopped")
    print("👋 Live Interview System stopped")
    sys.exit(0)

def main():
    """Main startup function"""
    print("🚀 Live Interview System Startup")
    print("=" * 50)
    
    # Set up signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Please install missing dependencies first")
        return
    
    print("\n" + "=" * 50)
    
    # Check Redis installation
    if not check_redis_installed():
        print("❌ Redis server not found!")
        print("Please install Redis or ensure it's in your PATH")
        return
    
    # Start Redis
    global redis_process
    redis_process = start_redis()
    if not redis_process:
        print("❌ Failed to start Redis server")
        return
    
    print("\n" + "=" * 50)
    
    # Start Django
    global django_process
    django_process = start_django()
    if not django_process:
        print("❌ Failed to start Django server")
        redis_process.terminate()
        return
    
    print("\n" + "=" * 50)
    print("🎉 Live Interview System is now running!")
    print("\n📱 Access the system:")
    print("   • Interviewer: http://localhost:8000/interviewer/?session_id=test123")
    print("   • Candidate: http://localhost:8000/candidate-interview/?token=test123")
    print("\n🔧 Test WebSocket: python test_websocket.py")
    print("\n⏹️  Press Ctrl+C to stop all servers")
    print("=" * 50)
    
    try:
        # Keep the script running
        while True:
            time.sleep(1)
            
            # Check if processes are still running
            if redis_process.poll() is not None:
                print("❌ Redis server stopped unexpectedly")
                break
            if django_process.poll() is not None:
                print("❌ Django server stopped unexpectedly")
                break
                
    except KeyboardInterrupt:
        pass
    
    # Cleanup
    signal_handler(None, None)

if __name__ == "__main__":
    main()
