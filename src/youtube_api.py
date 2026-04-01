"""YouTube API integration for fetching and uploading videos."""
import os
import pickle
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from loguru import logger


# YouTube API scopes
SCOPES = [
    'https://www.googleapis.com/auth/youtube.readonly',
    'https://www.googleapis.com/auth/youtube.upload',
    'https://www.googleapis.com/auth/youtube.force-ssl'
]


class YouTubeAPI:
    """YouTube API client for fetching and uploading videos."""
    
    def __init__(self, api_key: str, credentials_file: str = "client_secrets.json"):
        """Initialize YouTube API client.
        
        Args:
            api_key: YouTube Data API key
            credentials_file: Path to OAuth credentials file
        """
        self.api_key = api_key
        self.credentials_file = credentials_file
        self.service = None
        self.authenticated_service = None
        self._initialize_service()
    
    def _initialize_service(self) -> None:
        """Initialize YouTube API service."""
        # Initialize with OAuth for all operations
        try:
            self.service = self._get_authenticated_service()
            logger.info("YouTube API service initialized with OAuth")
        except Exception as e:
            logger.warning(f"Could not initialize OAuth service: {e}")
            logger.info("Service will be initialized on first use")
            self.service = None
    
    def _get_authenticated_service(self) -> Any:
        """Get authenticated YouTube service for uploads.
        
        Returns:
            Authenticated YouTube service
        """
        if self.authenticated_service:
            return self.authenticated_service
        
        creds = None
        token_file = Path('token.pickle')
        
        # Load existing credentials
        if token_file.exists():
            with open(token_file, 'rb') as token:
                creds = pickle.load(token)
        
        # Refresh or get new credentials
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                logger.info("Refreshing expired credentials")
                creds.refresh(Request())
            else:
                if not Path(self.credentials_file).exists():
                    logger.error(f"Credentials file not found: {self.credentials_file}")
                    raise FileNotFoundError(f"OAuth credentials file not found: {self.credentials_file}")
                
                logger.info("Starting OAuth flow for new credentials")
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, SCOPES)
                creds = flow.run_local_server(port=0)
            
            # Save credentials
            with open(token_file, 'wb') as token:
                pickle.dump(creds, token)
            logger.info("Credentials saved")
        
        self.authenticated_service = build('youtube', 'v3', credentials=creds)
        logger.info("Authenticated YouTube service initialized")
        return self.authenticated_service
    
    def get_channel_videos(self, channel_id: str, max_results: int = 5,
                          published_after: Optional[datetime] = None) -> List[Dict[str, Any]]:
        """Get recent videos from a channel.
        
        Args:
            channel_id: YouTube channel ID
            max_results: Maximum number of videos to fetch
            published_after: Only fetch videos published after this date
            
        Returns:
            List of video information dictionaries
        """
        try:
            # Get uploads playlist ID
            channel_response = self.service.channels().list(
                part='contentDetails',
                id=channel_id
            ).execute()
            
            if not channel_response.get('items'):
                logger.warning(f"Channel not found: {channel_id}")
                return []
            
            uploads_playlist_id = channel_response['items'][0]['contentDetails']['relatedPlaylists']['uploads']
            
            # Get videos from uploads playlist
            playlist_request = self.service.playlistItems().list(
                part='snippet,contentDetails',
                playlistId=uploads_playlist_id,
                maxResults=max_results
            )
            
            videos = []
            while playlist_request and len(videos) < max_results:
                playlist_response = playlist_request.execute()
                
                for item in playlist_response.get('items', []):
                    video_id = item['contentDetails']['videoId']
                    published_at = datetime.fromisoformat(
                        item['snippet']['publishedAt'].replace('Z', '+00:00')
                    )
                    
                    # Filter by date if specified
                    if published_after and published_at < published_after:
                        continue
                    
                    # Get detailed video info
                    video_info = self.get_video_details(video_id)
                    if video_info:
                        videos.append(video_info)
                
                playlist_request = self.service.playlistItems().list_next(
                    playlist_request, playlist_response
                )
            
            logger.info(f"Fetched {len(videos)} videos from channel {channel_id}")
            return videos
            
        except Exception as e:
            logger.error(f"Error fetching videos from channel {channel_id}: {e}")
            return []
    
    def get_video_details(self, video_id: str) -> Optional[Dict[str, Any]]:
        """Get detailed information about a video.
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            Video information dictionary or None
        """
        try:
            response = self.service.videos().list(
                part='snippet,contentDetails,statistics',
                id=video_id
            ).execute()
            
            if not response.get('items'):
                logger.warning(f"Video not found: {video_id}")
                return None
            
            item = response['items'][0]
            
            # Parse duration (ISO 8601 format)
            duration_str = item['contentDetails']['duration']
            duration_seconds = self._parse_duration(duration_str)
            
            video_info = {
                'video_id': video_id,
                'title': item['snippet']['title'],
                'description': item['snippet']['description'],
                'channel_id': item['snippet']['channelId'],
                'channel_title': item['snippet']['channelTitle'],
                'published_at': item['snippet']['publishedAt'],
                'duration_seconds': duration_seconds,
                'view_count': int(item['statistics'].get('viewCount', 0)),
                'like_count': int(item['statistics'].get('likeCount', 0)),
                'comment_count': int(item['statistics'].get('commentCount', 0)),
                'tags': item['snippet'].get('tags', []),
                'category_id': item['snippet']['categoryId'],
                'thumbnail_url': item['snippet']['thumbnails']['high']['url'],
                'video_url': f"https://www.youtube.com/watch?v={video_id}"
            }
            
            return video_info
            
        except Exception as e:
            logger.error(f"Error fetching video details for {video_id}: {e}")
            return None
    
    def _parse_duration(self, duration_str: str) -> int:
        """Parse ISO 8601 duration to seconds.
        
        Args:
            duration_str: ISO 8601 duration string (e.g., "PT15M33S")
            
        Returns:
            Duration in seconds
        """
        import re
        
        pattern = r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?'
        match = re.match(pattern, duration_str)
        
        if not match:
            return 0
        
        hours = int(match.group(1) or 0)
        minutes = int(match.group(2) or 0)
        seconds = int(match.group(3) or 0)
        
        return hours * 3600 + minutes * 60 + seconds
    
    def get_viral_videos(self, channel_id: str, min_views: int = 100000,
                        max_results: int = 10) -> List[Dict[str, Any]]:
        """Get viral videos from a channel sorted by view count.
        
        Args:
            channel_id: YouTube channel ID
            min_views: Minimum view count to consider viral
            max_results: Maximum number of videos to fetch
            
        Returns:
            List of viral video information dictionaries
        """
        videos = self.get_channel_videos(channel_id, max_results=50)
        
        # Filter and sort by view count
        viral_videos = [
            v for v in videos 
            if v['view_count'] >= min_views
        ]
        viral_videos.sort(key=lambda x: x['view_count'], reverse=True)
        
        logger.info(f"Found {len(viral_videos)} viral videos from channel {channel_id}")
        return viral_videos[:max_results]
    
    def upload_video(self, video_path: str, title: str, description: str,
                    tags: List[str], category_id: str = "22",
                    privacy_status: str = "public") -> Optional[str]:
        """Upload a video to YouTube.
        
        Args:
            video_path: Path to video file
            title: Video title
            description: Video description
            tags: List of tags
            category_id: YouTube category ID (22 = People & Blogs)
            privacy_status: Privacy status (public, private, unlisted)
            
        Returns:
            Uploaded video ID or None if failed
        """
        try:
            service = self._get_authenticated_service()
            
            body = {
                'snippet': {
                    'title': title,
                    'description': description,
                    'tags': tags,
                    'categoryId': category_id
                },
                'status': {
                    'privacyStatus': privacy_status,
                    'selfDeclaredMadeForKids': False
                }
            }
            
            media = MediaFileUpload(
                video_path,
                chunksize=-1,
                resumable=True,
                mimetype='video/*'
            )
            
            logger.info(f"Uploading video: {title}")
            request = service.videos().insert(
                part=','.join(body.keys()),
                body=body,
                media_body=media
            )
            
            response = request.execute()
            video_id = response['id']
            
            logger.info(f"Video uploaded successfully: {video_id}")
            logger.info(f"Video URL: https://www.youtube.com/watch?v={video_id}")
            
            return video_id
            
        except Exception as e:
            logger.error(f"Error uploading video: {e}")
            return None
    
    def get_my_subscriptions(self) -> List[str]:
        """Get list of channel IDs the authenticated user is subscribed to.
        
        Returns:
            List of channel IDs
        """
        try:
            service = self._get_authenticated_service()
            
            subscriptions = []
            request = service.subscriptions().list(
                part='snippet',
                mine=True,
                maxResults=50
            )
            
            while request:
                response = request.execute()
                
                for item in response.get('items', []):
                    channel_id = item['snippet']['resourceId']['channelId']
                    subscriptions.append(channel_id)
                
                request = service.subscriptions().list_next(request, response)
            
            logger.info(f"Found {len(subscriptions)} subscriptions")
            return subscriptions
            
        except Exception as e:
            logger.error(f"Error fetching subscriptions: {e}")
            return []

# Made with Bob
