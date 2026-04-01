"""Comment Reply Agent - AI-powered automatic comment responses."""
import time
from typing import Dict, Any, List, Optional
from groq import Groq
from loguru import logger


class CommentReplyAgent:
    """Automatically replies to YouTube comments with AI-generated responses."""
    
    def __init__(self, config: Dict[str, Any], youtube_api):
        """Initialize comment reply agent.
        
        Args:
            config: Configuration dictionary
            youtube_api: YouTube API instance
        """
        self.config = config
        self.youtube_api = youtube_api
        
        # Initialize Groq for AI responses
        groq_config = config.get('groq', {})
        api_key = groq_config.get('api_key') or config.get('ai_provider', {}).get('groq_api_key')
        
        if api_key:
            self.client = Groq(api_key=api_key)
            self.use_ai = True
            logger.info("AI comment replies enabled with Groq")
        else:
            self.client = None
            self.use_ai = False
            logger.warning("AI comment replies disabled - no API key")
        
        # Reply settings
        self.reply_settings = config.get('comment_reply', {
            'enabled': True,
            'max_replies_per_run': 50,
            'reply_delay_seconds': 2,
            'skip_spam': True,
            'skip_offensive': True,
            'tone': 'friendly',  # friendly, professional, casual
            'max_reply_length': 500
        })
    
    def process_comments(self, video_id: str) -> Dict[str, Any]:
        """Process and reply to comments on a video.
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            Processing results
        """
        if not self.reply_settings.get('enabled', True):
            logger.info("Comment replies disabled in config")
            return {'status': 'disabled', 'replies': 0}
        
        try:
            # Get comments
            comments = self._get_comments(video_id)
            logger.info(f"Found {len(comments)} comments to process")
            
            # Filter comments
            comments_to_reply = self._filter_comments(comments)
            logger.info(f"Filtered to {len(comments_to_reply)} comments needing replies")
            
            # Limit number of replies
            max_replies = self.reply_settings.get('max_replies_per_run', 50)
            comments_to_reply = comments_to_reply[:max_replies]
            
            # Reply to comments
            replies_sent = 0
            for comment in comments_to_reply:
                try:
                    reply_text = self._generate_reply(comment)
                    if reply_text:
                        self._post_reply(comment['id'], reply_text)
                        replies_sent += 1
                        logger.info(f"Replied to comment: {comment['text'][:50]}...")
                        
                        # Delay between replies
                        delay = self.reply_settings.get('reply_delay_seconds', 2)
                        time.sleep(delay)
                except Exception as e:
                    logger.error(f"Error replying to comment: {e}")
                    continue
            
            return {
                'status': 'success',
                'total_comments': len(comments),
                'filtered_comments': len(comments_to_reply),
                'replies_sent': replies_sent
            }
            
        except Exception as e:
            logger.error(f"Error processing comments: {e}")
            return {'status': 'error', 'error': str(e), 'replies': 0}
    
    def _get_comments(self, video_id: str) -> List[Dict[str, Any]]:
        """Get comments from a video.
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            List of comments
        """
        try:
            request = self.youtube_api.service.commentThreads().list(
                part="snippet",
                videoId=video_id,
                maxResults=100,
                order="time"
            )
            response = request.execute()
            
            comments = []
            for item in response.get('items', []):
                snippet = item['snippet']['topLevelComment']['snippet']
                comments.append({
                    'id': item['id'],
                    'text': snippet['textDisplay'],
                    'author': snippet['authorDisplayName'],
                    'likes': snippet['likeCount'],
                    'published': snippet['publishedAt'],
                    'has_reply': item['snippet']['totalReplyCount'] > 0
                })
            
            return comments
            
        except Exception as e:
            logger.error(f"Error getting comments: {e}")
            return []
    
    def _filter_comments(self, comments: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Filter comments that need replies.
        
        Args:
            comments: List of all comments
            
        Returns:
            Filtered list of comments
        """
        filtered = []
        
        for comment in comments:
            # Skip if already has reply
            if comment['has_reply']:
                continue
            
            # Skip spam
            if self.reply_settings.get('skip_spam', True):
                if self._is_spam(comment['text']):
                    continue
            
            # Skip offensive
            if self.reply_settings.get('skip_offensive', True):
                if self._is_offensive(comment['text']):
                    continue
            
            filtered.append(comment)
        
        return filtered
    
    def _is_spam(self, text: str) -> bool:
        """Check if comment is spam.
        
        Args:
            text: Comment text
            
        Returns:
            True if spam
        """
        spam_indicators = [
            'check out my channel',
            'subscribe to me',
            'click here',
            'free money',
            'make money fast',
            'http://',
            'https://',
            'bit.ly',
            'tinyurl'
        ]
        
        text_lower = text.lower()
        return any(indicator in text_lower for indicator in spam_indicators)
    
    def _is_offensive(self, text: str) -> bool:
        """Check if comment is offensive.
        
        Args:
            text: Comment text
            
        Returns:
            True if offensive
        """
        # Basic offensive word filter
        offensive_words = [
            'hate', 'stupid', 'idiot', 'dumb', 'trash',
            'garbage', 'worst', 'terrible', 'awful'
        ]
        
        text_lower = text.lower()
        return any(word in text_lower for word in offensive_words)
    
    def _generate_reply(self, comment: Dict[str, Any]) -> Optional[str]:
        """Generate AI reply to comment.
        
        Args:
            comment: Comment dictionary
            
        Returns:
            Reply text or None
        """
        if self.use_ai:
            return self._generate_ai_reply(comment)
        else:
            return self._generate_template_reply(comment)
    
    def _generate_ai_reply(self, comment: Dict[str, Any]) -> Optional[str]:
        """Generate AI-powered reply.
        
        Args:
            comment: Comment dictionary
            
        Returns:
            AI-generated reply
        """
        try:
            tone = self.reply_settings.get('tone', 'friendly')
            max_length = self.reply_settings.get('max_reply_length', 500)
            
            prompt = f"""Generate a {tone} reply to this YouTube comment:

Comment: "{comment['text']}"
Author: {comment['author']}

Requirements:
1. Be {tone} and polite
2. Maximum {max_length} characters
3. Thank them for watching/commenting
4. Address their comment directly
5. Encourage engagement (like, subscribe, share)
6. Keep it natural and conversational
7. No emojis or special characters
8. Professional but warm tone

Generate only the reply text:"""

            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a friendly YouTube content creator who engages positively with your audience. You write warm, genuine replies that make viewers feel valued."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=200
            )
            
            reply = response.choices[0].message.content.strip()
            
            # Remove quotes if present
            reply = reply.strip('"\'')
            
            # Ensure length limit
            if len(reply) > max_length:
                reply = reply[:max_length-3] + "..."
            
            logger.info(f"Generated AI reply: {reply[:50]}...")
            return reply
            
        except Exception as e:
            logger.error(f"Error generating AI reply: {e}")
            return self._generate_template_reply(comment)
    
    def _generate_template_reply(self, comment: Dict[str, Any]) -> str:
        """Generate template-based reply.
        
        Args:
            comment: Comment dictionary
            
        Returns:
            Template reply
        """
        templates = [
            f"Thanks for watching, {comment['author']}! Glad you enjoyed the video. Don't forget to subscribe for more content!",
            f"Appreciate your comment, {comment['author']}! Your support means a lot. Stay tuned for more videos!",
            f"Thank you {comment['author']}! Great to have you here. Make sure to hit that subscribe button!",
            f"Thanks for the feedback, {comment['author']}! More content coming soon. Subscribe to stay updated!",
            f"Appreciate you watching, {comment['author']}! Your engagement helps the channel grow. Thanks!"
        ]
        
        import random
        return random.choice(templates)
    
    def _post_reply(self, comment_id: str, reply_text: str) -> bool:
        """Post reply to a comment.
        
        Args:
            comment_id: Comment thread ID
            reply_text: Reply text
            
        Returns:
            True if successful
        """
        try:
            request = self.youtube_api.service.comments().insert(
                part="snippet",
                body={
                    "snippet": {
                        "parentId": comment_id,
                        "textOriginal": reply_text
                    }
                }
            )
            request.execute()
            return True
            
        except Exception as e:
            logger.error(f"Error posting reply: {e}")
            return False
    
    def process_all_recent_videos(self, max_videos: int = 10) -> Dict[str, Any]:
        """Process comments on recent videos.
        
        Args:
            max_videos: Maximum number of videos to process
            
        Returns:
            Processing results
        """
        try:
            # Get recent videos
            videos = self._get_recent_videos(max_videos)
            logger.info(f"Processing comments on {len(videos)} recent videos")
            
            total_replies = 0
            results = []
            
            for video in videos:
                result = self.process_comments(video['id'])
                total_replies += result.get('replies_sent', 0)
                results.append({
                    'video_id': video['id'],
                    'video_title': video['title'],
                    'result': result
                })
                
                # Delay between videos
                time.sleep(5)
            
            return {
                'status': 'success',
                'videos_processed': len(videos),
                'total_replies': total_replies,
                'results': results
            }
            
        except Exception as e:
            logger.error(f"Error processing recent videos: {e}")
            return {'status': 'error', 'error': str(e)}
    
    def _get_recent_videos(self, max_results: int = 10) -> List[Dict[str, Any]]:
        """Get recent videos from channel.
        
        Args:
            max_results: Maximum number of videos
            
        Returns:
            List of videos
        """
        try:
            channel_id = self.config.get('youtube', {}).get('channel_id')
            
            request = self.youtube_api.service.search().list(
                part="snippet",
                channelId=channel_id,
                maxResults=max_results,
                order="date",
                type="video"
            )
            response = request.execute()
            
            videos = []
            for item in response.get('items', []):
                videos.append({
                    'id': item['id']['videoId'],
                    'title': item['snippet']['title'],
                    'published': item['snippet']['publishedAt']
                })
            
            return videos
            
        except Exception as e:
            logger.error(f"Error getting recent videos: {e}")
            return []


# Made with Bob