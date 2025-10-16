#!/usr/bin/env python3
"""
Test script for video stream integration
"""
import requests
import numpy as np
import cv2
import json

def test_video_stream_endpoint():
    """Test the video stream endpoint with a dummy image"""
    
    # Create a dummy image (640x640 black image)
    dummy_image = np.zeros((640, 640, 3), dtype=np.uint8)
    
    # Encode as JPEG
    _, buffer = cv2.imencode('.jpg', dummy_image)
    image_bytes = buffer.tobytes()
    
    # Prepare the request
    url = 'http://localhost:8000/video_stream/'
    files = {'image': ('test.jpg', image_bytes, 'image/jpeg')}
    
    try:
        print("Testing video stream endpoint...")
        response = requests.post(url, files=files)
        
        if response.status_code == 200:
            data = response.json()
            print("✓ Video stream endpoint working!")
            print(f"Response: {json.dumps(data, indent=2)}")
        else:
            print(f"✗ Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to server. Make sure Django server is running on port 8000.")
    except Exception as e:
        print(f"✗ Error: {e}")

def test_log_endpoint():
    """Test the log endpoint"""
    
    url = 'http://localhost:8000/get_log/'
    
    try:
        print("\nTesting log endpoint...")
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            print("✓ Log endpoint working!")
            print(f"Found {len(data.get('logs', []))} log entries")
        else:
            print(f"✗ Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to server. Make sure Django server is running on port 8000.")
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    print("=== Video Stream Integration Test ===\n")
    test_video_stream_endpoint()
    test_log_endpoint()
    print("\n=== Test Complete ===")
