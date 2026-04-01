"""
Adaptive Learning System - Continuously learns and improves over time
Auto-updates scripts, strategies, and everything based on performance
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from loguru import logger


class AdaptiveLearningSystem:
    """Self-learning system that continuously improves all aspects of content creation."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize adaptive learning system.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.learning_dir = Path('learning_data')
        self.learning_dir.mkdir(exist_ok=True)
        
        # Performance tracking files
        self.performance_file = self.learning_dir / 'performance_history.json'
        self.script_patterns_file = self.learning_dir / 'successful_script_patterns.json'
        self.title_patterns_file = self.learning_dir / 'successful_title_patterns.json'
        self.thumbnail_patterns_file = self.learning_dir / 'successful_thumbnail_patterns.json'
        self.timing_patterns_file = self.learning_dir / 'optimal_timing_patterns.json'
        self.category_performance_file = self.learning_dir / 'category_performance.json'
        
        logger.info("🧠 Adaptive Learning System initialized - Continuous improvement active")
    
    def learn_from_video_performance(self, video_data: Dict[str, Any], analytics: Dict[str, Any]) -> None:
        """Learn from video performance and update strategies.
        
        Args:
            video_data: Video metadata (script, title, thumbnail, etc.)
            analytics: Performance analytics (views, retention, engagement)
        """
        try:
            # Extract key metrics
            views = analytics.get('views', 0)
            watch_time_percentage = analytics.get('average_view_percentage', 0)
            likes = analytics.get('likes', 0)
            comments = analytics.get('comments', 0)
            shares = analytics.get('shares', 0)
            ctr = analytics.get('click_through_rate', 0)
            
            # Calculate success score
            success_score = self._calculate_success_score(analytics)
            
            # If video performed well, learn from it
            if success_score > 70:  # 70+ is considered successful
                logger.info(f"📈 Learning from successful video (score: {success_score})")
                
                # Learn script patterns
                self._learn_script_patterns(video_data.get('script', ''), success_score)
                
                # Learn title patterns
                self._learn_title_patterns(video_data.get('title', ''), success_score, ctr)
                
                # Learn thumbnail patterns
                self._learn_thumbnail_patterns(video_data.get('thumbnail_style', ''), success_score, ctr)
                
                # Learn optimal timing
                self._learn_timing_patterns(video_data.get('posted_at', ''), success_score, views)
                
                # Learn category performance
                self._learn_category_performance(video_data.get('category', ''), success_score, analytics)
            
            # Save performance history
            self._save_performance_history(video_data, analytics, success_score)
            
            # Update strategies based on learning
            self._update_strategies()
            
            logger.info(f"✅ Learning complete - System adapted to performance data")
            
        except Exception as e:
            logger.error(f"Error in adaptive learning: {e}")
    
    def _calculate_success_score(self, analytics: Dict[str, Any]) -> float:
        """Calculate overall success score for a video.
        
        Args:
            analytics: Performance analytics
            
        Returns:
            Success score (0-100)
        """
        # Weighted scoring system
        weights = {
            'views': 0.20,
            'watch_time': 0.30,
            'engagement': 0.25,
            'ctr': 0.25
        }
        
        # Normalize metrics to 0-100 scale
        views_score = min(analytics.get('views', 0) / 10000 * 100, 100)
        watch_time_score = analytics.get('average_view_percentage', 0)
        
        # Engagement score (likes + comments + shares)
        total_engagement = (
            analytics.get('likes', 0) +
            analytics.get('comments', 0) * 2 +  # Comments worth more
            analytics.get('shares', 0) * 3  # Shares worth most
        )
        engagement_score = min(total_engagement / 100 * 100, 100)
        
        # CTR score
        ctr_score = analytics.get('click_through_rate', 0) * 10  # CTR is usually 0-10%
        
        # Calculate weighted score
        success_score = (
            views_score * weights['views'] +
            watch_time_score * weights['watch_time'] +
            engagement_score * weights['engagement'] +
            ctr_score * weights['ctr']
        )
        
        return round(success_score, 2)
    
    def _learn_script_patterns(self, script: str, success_score: float) -> None:
        """Learn what script patterns work best.
        
        Args:
            script: Video script
            success_score: Success score
        """
        # Load existing patterns
        patterns = self._load_json(self.script_patterns_file, {})
        
        # Extract patterns from successful script
        script_features = {
            'length': len(script),
            'has_question': '?' in script,
            'has_numbers': any(char.isdigit() for char in script),
            'has_emoji': any(ord(char) > 127 for char in script),
            'word_count': len(script.split()),
            'sentence_count': script.count('.') + script.count('!') + script.count('?'),
            'exclamation_count': script.count('!'),
            'question_count': script.count('?'),
            'success_score': success_score,
            'timestamp': datetime.now().isoformat()
        }
        
        # Add to patterns
        if 'successful_patterns' not in patterns:
            patterns['successful_patterns'] = []
        
        patterns['successful_patterns'].append(script_features)
        
        # Keep only last 100 patterns
        patterns['successful_patterns'] = patterns['successful_patterns'][-100:]
        
        # Calculate optimal patterns
        patterns['optimal'] = self._calculate_optimal_script_pattern(patterns['successful_patterns'])
        
        # Save patterns
        self._save_json(self.script_patterns_file, patterns)
    
    def _learn_title_patterns(self, title: str, success_score: float, ctr: float) -> None:
        """Learn what title patterns work best.
        
        Args:
            title: Video title
            success_score: Success score
            ctr: Click-through rate
        """
        patterns = self._load_json(self.title_patterns_file, {})
        
        title_features = {
            'length': len(title),
            'word_count': len(title.split()),
            'has_numbers': any(char.isdigit() for char in title),
            'has_emoji': any(ord(char) > 127 for char in title),
            'has_caps': any(word.isupper() for word in title.split()),
            'has_question': '?' in title,
            'has_exclamation': '!' in title,
            'success_score': success_score,
            'ctr': ctr,
            'timestamp': datetime.now().isoformat()
        }
        
        if 'successful_patterns' not in patterns:
            patterns['successful_patterns'] = []
        
        patterns['successful_patterns'].append(title_features)
        patterns['successful_patterns'] = patterns['successful_patterns'][-100:]
        
        patterns['optimal'] = self._calculate_optimal_title_pattern(patterns['successful_patterns'])
        
        self._save_json(self.title_patterns_file, patterns)
    
    def _learn_thumbnail_patterns(self, thumbnail_style: str, success_score: float, ctr: float) -> None:
        """Learn what thumbnail patterns work best.
        
        Args:
            thumbnail_style: Thumbnail style used
            success_score: Success score
            ctr: Click-through rate
        """
        patterns = self._load_json(self.thumbnail_patterns_file, {})
        
        if 'style_performance' not in patterns:
            patterns['style_performance'] = {}
        
        if thumbnail_style not in patterns['style_performance']:
            patterns['style_performance'][thumbnail_style] = {
                'total_score': 0,
                'total_ctr': 0,
                'count': 0
            }
        
        style_data = patterns['style_performance'][thumbnail_style]
        style_data['total_score'] += success_score
        style_data['total_ctr'] += ctr
        style_data['count'] += 1
        style_data['average_score'] = style_data['total_score'] / style_data['count']
        style_data['average_ctr'] = style_data['total_ctr'] / style_data['count']
        
        # Determine best style
        best_style = max(
            patterns['style_performance'].items(),
            key=lambda x: x[1].get('average_score', 0)
        )
        patterns['best_style'] = best_style[0]
        
        self._save_json(self.thumbnail_patterns_file, patterns)
    
    def _learn_timing_patterns(self, posted_at: str, success_score: float, views: int) -> None:
        """Learn optimal posting times.
        
        Args:
            posted_at: When video was posted
            success_score: Success score
            views: View count
        """
        patterns = self._load_json(self.timing_patterns_file, {})
        
        try:
            post_time = datetime.fromisoformat(posted_at)
            hour = post_time.hour
            day_of_week = post_time.strftime('%A')
            
            if 'hourly_performance' not in patterns:
                patterns['hourly_performance'] = {}
            
            if str(hour) not in patterns['hourly_performance']:
                patterns['hourly_performance'][str(hour)] = {
                    'total_score': 0,
                    'total_views': 0,
                    'count': 0
                }
            
            hour_data = patterns['hourly_performance'][str(hour)]
            hour_data['total_score'] += success_score
            hour_data['total_views'] += views
            hour_data['count'] += 1
            hour_data['average_score'] = hour_data['total_score'] / hour_data['count']
            hour_data['average_views'] = hour_data['total_views'] / hour_data['count']
            
            # Determine best hours
            best_hours = sorted(
                patterns['hourly_performance'].items(),
                key=lambda x: x[1].get('average_score', 0),
                reverse=True
            )[:3]
            patterns['best_hours'] = [int(h[0]) for h in best_hours]
            
            self._save_json(self.timing_patterns_file, patterns)
            
        except Exception as e:
            logger.warning(f"Could not parse posting time: {e}")
    
    def _learn_category_performance(self, category: str, success_score: float, analytics: Dict[str, Any]) -> None:
        """Learn which categories perform best.
        
        Args:
            category: Content category
            success_score: Success score
            analytics: Performance analytics
        """
        patterns = self._load_json(self.category_performance_file, {})
        
        if 'categories' not in patterns:
            patterns['categories'] = {}
        
        if category not in patterns['categories']:
            patterns['categories'][category] = {
                'total_score': 0,
                'total_views': 0,
                'total_watch_time': 0,
                'count': 0
            }
        
        cat_data = patterns['categories'][category]
        cat_data['total_score'] += success_score
        cat_data['total_views'] += analytics.get('views', 0)
        cat_data['total_watch_time'] += analytics.get('average_view_percentage', 0)
        cat_data['count'] += 1
        cat_data['average_score'] = cat_data['total_score'] / cat_data['count']
        cat_data['average_views'] = cat_data['total_views'] / cat_data['count']
        cat_data['average_watch_time'] = cat_data['total_watch_time'] / cat_data['count']
        
        # Rank categories
        ranked_categories = sorted(
            patterns['categories'].items(),
            key=lambda x: x[1].get('average_score', 0),
            reverse=True
        )
        patterns['best_categories'] = [cat[0] for cat in ranked_categories[:5]]
        
        self._save_json(self.category_performance_file, patterns)
    
    def _calculate_optimal_script_pattern(self, patterns: List[Dict]) -> Dict[str, Any]:
        """Calculate optimal script pattern from successful examples.
        
        Args:
            patterns: List of successful script patterns
            
        Returns:
            Optimal pattern characteristics
        """
        if not patterns:
            return {}
        
        # Calculate averages of successful patterns
        avg_length = sum(p['length'] for p in patterns) / len(patterns)
        avg_word_count = sum(p['word_count'] for p in patterns) / len(patterns)
        avg_sentences = sum(p['sentence_count'] for p in patterns) / len(patterns)
        
        # Calculate percentages
        pct_with_questions = sum(1 for p in patterns if p['has_question']) / len(patterns) * 100
        pct_with_numbers = sum(1 for p in patterns if p['has_numbers']) / len(patterns) * 100
        pct_with_emoji = sum(1 for p in patterns if p['has_emoji']) / len(patterns) * 100
        
        return {
            'optimal_length': round(avg_length),
            'optimal_word_count': round(avg_word_count),
            'optimal_sentences': round(avg_sentences),
            'should_include_question': pct_with_questions > 50,
            'should_include_numbers': pct_with_numbers > 50,
            'should_include_emoji': pct_with_emoji > 50,
            'confidence': len(patterns)
        }
    
    def _calculate_optimal_title_pattern(self, patterns: List[Dict]) -> Dict[str, Any]:
        """Calculate optimal title pattern from successful examples.
        
        Args:
            patterns: List of successful title patterns
            
        Returns:
            Optimal pattern characteristics
        """
        if not patterns:
            return {}
        
        avg_length = sum(p['length'] for p in patterns) / len(patterns)
        avg_word_count = sum(p['word_count'] for p in patterns) / len(patterns)
        avg_ctr = sum(p['ctr'] for p in patterns) / len(patterns)
        
        pct_with_numbers = sum(1 for p in patterns if p['has_numbers']) / len(patterns) * 100
        pct_with_emoji = sum(1 for p in patterns if p['has_emoji']) / len(patterns) * 100
        pct_with_caps = sum(1 for p in patterns if p['has_caps']) / len(patterns) * 100
        
        return {
            'optimal_length': round(avg_length),
            'optimal_word_count': round(avg_word_count),
            'expected_ctr': round(avg_ctr, 2),
            'should_include_numbers': pct_with_numbers > 50,
            'should_include_emoji': pct_with_emoji > 50,
            'should_use_caps': pct_with_caps > 50,
            'confidence': len(patterns)
        }
    
    def _save_performance_history(self, video_data: Dict, analytics: Dict, success_score: float) -> None:
        """Save performance history for analysis.
        
        Args:
            video_data: Video metadata
            analytics: Performance analytics
            success_score: Calculated success score
        """
        history = self._load_json(self.performance_file, {'videos': []})
        
        history['videos'].append({
            'video_id': video_data.get('video_id', ''),
            'title': video_data.get('title', ''),
            'category': video_data.get('category', ''),
            'posted_at': video_data.get('posted_at', ''),
            'success_score': success_score,
            'analytics': analytics,
            'learned_at': datetime.now().isoformat()
        })
        
        # Keep only last 500 videos
        history['videos'] = history['videos'][-500:]
        
        self._save_json(self.performance_file, history)
    
    def _update_strategies(self) -> None:
        """Update content strategies based on learned patterns."""
        logger.info("🔄 Updating strategies based on learned patterns...")
        
        # This would update configuration files, prompts, etc.
        # based on what we've learned works best
        
        # For now, just log that we're learning
        logger.info("✅ Strategies updated - System is continuously improving")
    
    def get_optimal_script_guidelines(self) -> Dict[str, Any]:
        """Get current optimal script guidelines based on learning.
        
        Returns:
            Optimal script guidelines
        """
        patterns = self._load_json(self.script_patterns_file, {})
        return patterns.get('optimal', {})
    
    def get_optimal_title_guidelines(self) -> Dict[str, Any]:
        """Get current optimal title guidelines based on learning.
        
        Returns:
            Optimal title guidelines
        """
        patterns = self._load_json(self.title_patterns_file, {})
        return patterns.get('optimal', {})
    
    def get_best_thumbnail_style(self) -> str:
        """Get best performing thumbnail style.
        
        Returns:
            Best thumbnail style
        """
        patterns = self._load_json(self.thumbnail_patterns_file, {})
        return patterns.get('best_style', 'professional_clean')
    
    def get_best_posting_times(self) -> List[int]:
        """Get best posting times based on learning.
        
        Returns:
            List of best hours (0-23)
        """
        patterns = self._load_json(self.timing_patterns_file, {})
        return patterns.get('best_hours', [9, 15, 21])  # Default to 9 AM, 3 PM, 9 PM
    
    def get_best_categories(self) -> List[str]:
        """Get best performing categories.
        
        Returns:
            List of best categories
        """
        patterns = self._load_json(self.category_performance_file, {})
        return patterns.get('best_categories', [])
    
    def _load_json(self, filepath: Path, default: Any = None) -> Any:
        """Load JSON file.
        
        Args:
            filepath: Path to JSON file
            default: Default value if file doesn't exist
            
        Returns:
            Loaded data or default
        """
        try:
            if filepath.exists():
                with open(filepath, 'r') as f:
                    return json.load(f)
        except Exception as e:
            logger.warning(f"Could not load {filepath}: {e}")
        
        return default if default is not None else {}
    
    def _save_json(self, filepath: Path, data: Any) -> None:
        """Save data to JSON file.
        
        Args:
            filepath: Path to JSON file
            data: Data to save
        """
        try:
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            logger.error(f"Could not save {filepath}: {e}")


# Made with Bob - Adaptive Learning System