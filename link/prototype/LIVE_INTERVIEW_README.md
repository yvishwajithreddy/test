# Live Interview System - Real-Time Video Conferencing

This document describes the implementation of the real-time live interview system with video conferencing, chat, and screen sharing capabilities.

## 🚀 Features

### Core Functionality
- **Real-time Video Conferencing**: WebRTC-based peer-to-peer video communication
- **Live Chat**: Real-time messaging between interviewer and candidate
- **Screen Sharing**: Share screen content with other participants
- **Audio/Video Controls**: Mute/unmute microphone, enable/disable camera
- **Session Management**: Automatic session creation and management
- **Connection Status**: Real-time connection status monitoring

### Technical Features
- **WebSocket Communication**: Real-time bidirectional communication
- **WebRTC Integration**: Direct peer-to-peer video/audio streaming
- **Redis Channel Layer**: Scalable message routing and session management
- **Responsive UI**: Modern, mobile-friendly interface design

## 🏗️ Architecture

### Backend Components

#### 1. Django Channels
- **ASGI Application**: Supports both HTTP and WebSocket protocols
- **Channel Layers**: Redis-based message routing
- **WebSocket Consumers**: Handle real-time communication

#### 2. WebSocket Consumer (`employer_app/consumers.py`)
```python
class InterviewConsumer(AsyncWebsocketConsumer):
    # Handles WebSocket connections for interview sessions
    # Manages chat, video offers/answers, ICE candidates, screen sharing
    # Broadcasts messages to all participants in a session
```

#### 3. WebSocket Routing (`employer_app/routing.py`)
```python
websocket_urlpatterns = [
    re_path(r'ws/interview/(?P<session_id>\w+)/(?P<user_type>\w+)/$', 
            consumers.InterviewConsumer.as_asgi()),
]
```

#### 4. ASGI Configuration (`employer_project/asgi.py`)
```python
application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AllowedHostsOriginValidator(
        AuthMiddlewareStack(URLRouter(websocket_urlpatterns))
    ),
})
```

### Frontend Components

#### 1. Interviewer Interface (`templates/interviewer_interface.html`)
- **Video Display**: Main video area for remote participant
- **Self View**: Picture-in-picture local video
- **Control Panel**: Audio/video controls, screen sharing, chat
- **Status Indicators**: Connection status, recording timer

#### 2. Candidate Interface (`templates/CandidateInterviewPage.html`)
- **Video Display**: Main area for interviewer video
- **Thumbnail**: Local video preview
- **Control Panel**: Audio/video controls, screen sharing, hand raise
- **Chat Panel**: Real-time messaging interface

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8+
- Django 5.2+
- Redis Server
- Modern web browser with WebRTC support

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start Redis Server
```bash
# Windows
.\redis-server.exe redis.windows.conf

# Linux/Mac
redis-server
```

### 3. Configure Django Settings
```python
# employer_project/settings.py
INSTALLED_APPS = [
    # ... existing apps
    'channels',
]

# Django Channels Configuration
ASGI_APPLICATION = 'employer_project.asgi.application'

# Channel Layers for Redis
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            "hosts": [('127.0.0.1', 6379)],
        },
    },
}
```

### 4. Run Django Server
```bash
python manage.py runserver
```

## 📱 Usage

### Starting an Interview

#### 1. Interviewer Side
1. Navigate to the interviewer interface
2. URL format: `/interviewer/?session_id=<unique_session_id>`
3. Grant camera and microphone permissions
4. Wait for candidate to join

#### 2. Candidate Side
1. Navigate to the candidate interface
2. URL format: `/candidate-interview/?token=<interview_token>`
3. Grant camera and microphone permissions
4. Automatically connects to interviewer

### Real-time Features

#### Video Conferencing
- **Automatic Connection**: WebRTC peer connection established automatically
- **Video Quality**: Adaptive bitrate based on network conditions
- **Fallback Support**: STUN servers for NAT traversal

#### Chat System
- **Real-time Messaging**: Instant message delivery
- **User Identification**: Clear sender identification
- **Message History**: Scrollable chat history

#### Screen Sharing
- **One-click Sharing**: Simple screen share activation
- **Automatic Broadcasting**: Shared content sent to all participants
- **Quality Control**: Optimized image compression for bandwidth

#### Audio/Video Controls
- **Mute/Unmute**: Toggle microphone on/off
- **Camera Toggle**: Enable/disable video feed
- **Visual Feedback**: Button state changes indicate current status

## 🔌 API Reference

### WebSocket Message Types

#### Connection Messages
```json
{
    "type": "user_joined",
    "user": "Interviewer|Candidate",
    "session_id": "unique_session_id"
}
```

#### Chat Messages
```json
{
    "type": "chat",
    "sender": "user_name",
    "message": "chat_message_text"
}
```

#### WebRTC Messages
```json
// Video Offer
{
    "type": "video_offer",
    "offer": "RTCSessionDescription"
}

// Video Answer
{
    "type": "video_answer",
    "answer": "RTCSessionDescription"
}

// ICE Candidate
{
    "type": "ice_candidate",
    "candidate": "RTCIceCandidate"
}
```

#### Screen Sharing
```json
{
    "type": "screen_share",
    "image": "base64_encoded_image",
    "sender": "user_name"
}
```

#### Session Control
```json
{
    "type": "end_interview",
    "sender": "user_name"
}
```

## 🧪 Testing

### WebSocket Test
```bash
python test_websocket.py
```

### Manual Testing
1. Open interviewer interface in one browser tab
2. Open candidate interface in another browser tab
3. Verify video/audio connection
4. Test chat functionality
5. Test screen sharing
6. Test end interview functionality

## 🚨 Troubleshooting

### Common Issues

#### 1. WebSocket Connection Failed
- **Check**: Redis server is running
- **Check**: Django server is running
- **Check**: Browser console for errors
- **Solution**: Restart Redis and Django servers

#### 2. Video Not Displaying
- **Check**: Camera permissions granted
- **Check**: WebRTC support in browser
- **Check**: Network connectivity
- **Solution**: Refresh page and grant permissions

#### 3. Chat Not Working
- **Check**: WebSocket connection status
- **Check**: Browser console for errors
- **Check**: Redis connection
- **Solution**: Check network and restart services

#### 4. Screen Share Not Working
- **Check**: Browser supports `getDisplayMedia()`
- **Check**: Screen share permissions
- **Check**: WebSocket connection
- **Solution**: Use modern browser and grant permissions

### Debug Information
- **Connection Status**: Displayed in top-left corner
- **Browser Console**: Detailed error messages
- **Network Tab**: WebSocket connection status
- **Redis CLI**: Channel layer monitoring

## 🔒 Security Considerations

### WebSocket Security
- **Origin Validation**: Prevents cross-origin attacks
- **Authentication**: Session-based user validation
- **Input Validation**: Sanitized message handling

### Media Security
- **HTTPS Required**: Secure WebRTC connections
- **Permission-based**: Explicit user consent for media
- **Local Processing**: No server-side media storage

## 📈 Performance Optimization

### WebRTC Optimization
- **Adaptive Bitrate**: Automatic quality adjustment
- **ICE Candidate Filtering**: Optimized connection establishment
- **Bandwidth Management**: Efficient media streaming

### Redis Optimization
- **Connection Pooling**: Reuse Redis connections
- **Message Batching**: Group related messages
- **Memory Management**: Efficient channel layer usage

## 🚀 Future Enhancements

### Planned Features
- **Recording**: Interview recording and playback
- **Analytics**: Performance metrics and insights
- **Multi-party**: Support for multiple participants
- **File Sharing**: Document and file exchange
- **Whiteboard**: Collaborative drawing tools

### Technical Improvements
- **TURN Servers**: Better NAT traversal
- **Media Optimization**: Advanced codec support
- **Scalability**: Load balancing and clustering
- **Monitoring**: Real-time system health checks

## 📞 Support

For technical support or questions about the live interview system:

1. Check the troubleshooting section above
2. Review browser console for error messages
3. Verify Redis and Django server status
4. Test with the provided test script

## 📝 License

This live interview system is part of the FDI (Face Detection Interview) project.

---

**Note**: This system requires modern browsers with WebRTC support (Chrome 60+, Firefox 55+, Safari 11+).
