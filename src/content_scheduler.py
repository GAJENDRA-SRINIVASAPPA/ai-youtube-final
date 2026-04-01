"""Content scheduler for managing video posting schedule."""
import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import pytz
from loguru import logger


class ContentScheduler:
    """Manages video posting schedule and content queue."""
    
    def __init__(self, config: Dict[str, Any], timezone: str = "Asia/Calcutta"):
        """Initialize content scheduler.
        
        Args:
            config: Scheduling configuration
            timezone: Timezone for scheduling (default: IST)
        """
        self.config = config
        self.timezone = pytz.timezone(timezone)
        self.schedule_file = Path("schedule.json")
        self.schedule_data = self._load_schedule()
    
    def _load_schedule(self) -> Dict[str, Any]:
        """Load schedule data from file.
        
        Returns:
            Schedule data dictionary
        """
        if self.schedule_file.exists():
            try:
                with open(self.schedule_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                logger.info("Schedule data loaded")
                return data
            except Exception as e:
                logger.error(f"Error loading schedule: {e}")
        
        # Initialize new schedule
        return {
            'last_check': None,
            'last_post': None,
            'queue': [],
            'posted_videos': [],
            'channel_last_fetch': {}
        }
    
    def _save_schedule(self) -> None:
        """Save schedule data to file."""
        try:
            with open(self.schedule_file, 'w', encoding='utf-8') as f:
                json.dump(self.schedule_data, f, indent=2, default=str)
            logger.info("Schedule data saved")
        except Exception as e:
            logger.error(f"Error saving schedule: {e}")
    
    def should_check_for_new_videos(self) -> bool:
        """Check if it's time to fetch new videos.
        
        Returns:
            True if should check, False otherwise
        """
        check_interval_hours = self.config.get('check_interval_hours', 72)
        last_check = self.schedule_data.get('last_check')
        
        if not last_check:
            return True
        
        last_check_dt = datetime.fromisoformat(last_check)
        now = datetime.now(self.timezone)
        
        hours_since_check = (now - last_check_dt).total_seconds() / 3600
        
        should_check = hours_since_check >= check_interval_hours
        
        if should_check:
            logger.info(f"Time to check for new videos ({hours_since_check:.1f} hours since last check)")
        
        return should_check
    
    def update_last_check(self) -> None:
        """Update last check timestamp."""
        self.schedule_data['last_check'] = datetime.now(self.timezone).isoformat()
        self._save_schedule()
    
    def should_post_video(self) -> bool:
        """Check if it's time to post a video.
        
        Returns:
            True if should post, False otherwise
        """
        days_between_posts = self.config.get('days_between_posts', 1)
        max_videos_per_day = self.config.get('max_videos_per_day', 3)
        post_time_str = self.config.get('post_time_ist', '18:00')
        
        now = datetime.now(self.timezone)
        last_post = self.schedule_data.get('last_post')
        
        # Check if we have videos in queue
        if not self.schedule_data.get('queue'):
            logger.info("No videos in queue")
            return False
        
        # Check daily limit
        today_posts = self._count_today_posts()
        if today_posts >= max_videos_per_day:
            logger.info(f"Daily limit reached ({today_posts}/{max_videos_per_day})")
            return False
        
        # Check time since last post
        if last_post:
            last_post_dt = datetime.fromisoformat(last_post)
            days_since_post = (now - last_post_dt).total_seconds() / 86400
            
            if days_since_post < days_between_posts:
                logger.info(f"Too soon to post ({days_since_post:.1f} days since last post)")
                return False
        
        # Check if it's the right time of day
        post_hour, post_minute = map(int, post_time_str.split(':'))
        target_time = now.replace(hour=post_hour, minute=post_minute, second=0, microsecond=0)
        
        # Allow posting within 1 hour window
        time_diff = abs((now - target_time).total_seconds())
        if time_diff > 3600:
            logger.info(f"Not the right time to post (target: {post_time_str})")
            return False
        
        logger.info("Ready to post video")
        return True
    
    def _count_today_posts(self) -> int:
        """Count number of posts made today.
        
        Returns:
            Number of posts today
        """
        now = datetime.now(self.timezone)
        today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        
        count = 0
        for video in self.schedule_data.get('posted_videos', []):
            post_time = datetime.fromisoformat(video['posted_at'])
            if post_time >= today_start:
                count += 1
        
        return count
    
    def add_to_queue(self, video_info: Dict[str, Any], processed_path: str,
                    video_type: str = "short") -> None:
        """Add processed video to upload queue.
        
        Args:
            video_info: Original video information
            processed_path: Path to processed video file
            video_type: Type of video (short, part, full)
        """
        queue_item = {
            'video_id': video_info['video_id'],
            'original_title': video_info['title'],
            'channel_title': video_info['channel_title'],
            'processed_path': processed_path,
            'video_type': video_type,
            'added_at': datetime.now(self.timezone).isoformat(),
            'source_url': video_info['video_url'],
            'view_count': video_info.get('view_count', 0)
        }
        
        self.schedule_data['queue'].append(queue_item)
        self._save_schedule()
        
        logger.info(f"Added to queue: {video_info['title']} ({video_type})")
    
    def get_next_video(self) -> Optional[Dict[str, Any]]:
        """Get next video from queue.
        
        Returns:
            Next video to post or None if queue is empty
        """
        if not self.schedule_data.get('queue'):
            return None
        
        # Sort by view count (prioritize viral content)
        queue = sorted(
            self.schedule_data['queue'],
            key=lambda x: x.get('view_count', 0),
            reverse=True
        )
        
        return queue[0] if queue else None
    
    def mark_as_posted(self, queue_item: Dict[str, Any], uploaded_video_id: str) -> None:
        """Mark video as posted and remove from queue.
        
        Args:
            queue_item: Queue item that was posted
            uploaded_video_id: ID of uploaded video
        """
        # Add to posted videos
        posted_item = {
            **queue_item,
            'uploaded_video_id': uploaded_video_id,
            'posted_at': datetime.now(self.timezone).isoformat()
        }
        
        self.schedule_data['posted_videos'].append(posted_item)
        
        # Remove from queue
        self.schedule_data['queue'] = [
            item for item in self.schedule_data['queue']
            if item['video_id'] != queue_item['video_id'] or 
               item['processed_path'] != queue_item['processed_path']
        ]
        
        # Update last post time
        self.schedule_data['last_post'] = datetime.now(self.timezone).isoformat()
        
        self._save_schedule()
        
        logger.info(f"Marked as posted: {uploaded_video_id}")
    
    def should_use_viral_fallback(self) -> bool:
        """Check if should use viral video fallback.
        
        Returns:
            True if should use fallback, False otherwise
        """
        if not self.config.get('viral_fallback_enabled', True):
            return False
        
        fallback_days = self.config.get('viral_fallback_after_days', 2)
        last_check = self.schedule_data.get('last_check')
        
        if not last_check:
            return False
        
        last_check_dt = datetime.fromisoformat(last_check)
        now = datetime.now(self.timezone)
        
        days_since_check = (now - last_check_dt).total_seconds() / 86400
        
        # Use fallback if no new content for specified days and queue is empty
        should_fallback = (
            days_since_check >= fallback_days and 
            len(self.schedule_data.get('queue', [])) == 0
        )
        
        if should_fallback:
            logger.info(f"Using viral fallback ({days_since_check:.1f} days since last check)")
        
        return should_fallback
    
    def update_channel_fetch_time(self, channel_id: str) -> None:
        """Update last fetch time for a channel.
        
        Args:
            channel_id: YouTube channel ID
        """
        if 'channel_last_fetch' not in self.schedule_data:
            self.schedule_data['channel_last_fetch'] = {}
        
        self.schedule_data['channel_last_fetch'][channel_id] = datetime.now(self.timezone).isoformat()
        self._save_schedule()
    
    def get_queue_status(self) -> Dict[str, Any]:
        """Get current queue status.
        
        Returns:
            Queue status information
        """
        return {
            'queue_length': len(self.schedule_data.get('queue', [])),
            'posted_count': len(self.schedule_data.get('posted_videos', [])),
            'last_check': self.schedule_data.get('last_check'),
            'last_post': self.schedule_data.get('last_post'),
            'today_posts': self._count_today_posts()
        }
    
    def cleanup_old_posts(self, days: int = 30) -> None:
        """Remove old posted videos from history.
        
        Args:
            days: Keep posts from last N days
        """
        cutoff_date = datetime.now(self.timezone) - timedelta(days=days)
        
        original_count = len(self.schedule_data.get('posted_videos', []))
        
        self.schedule_data['posted_videos'] = [
            video for video in self.schedule_data.get('posted_videos', [])
            if datetime.fromisoformat(video['posted_at']) >= cutoff_date
        ]
        
        removed_count = original_count - len(self.schedule_data['posted_videos'])
        
        if removed_count > 0:
            self._save_schedule()
            logger.info(f"Cleaned up {removed_count} old posts")

# Made with Bob
