"""
Intelligent Partner System - Acts like a real human business partner
Monitors channel performance, adapts strategies, and manages monetization
"""
import os
import json
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
from loguru import logger


class IntelligentPartner:
    """AI-powered business partner that manages your YouTube channel intelligently."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize the intelligent partner system."""
        self.config = config
        self.state_file = "partner_state.json"
        self.state = self._load_state()
        
    def _load_state(self) -> Dict[str, Any]:
        """Load partner state from file."""
        if os.path.exists(self.state_file):
            with open(self.state_file, 'r') as f:
                return json.load(f)
        return {
            "monetization_enabled": False,
            "bank_details_provided": False,
            "total_videos_created": 0,
            "total_views": 0,
            "total_watch_hours": 0,
            "subscribers": 0,
            "estimated_revenue": 0.0,
            "last_check": None,
            "notifications_sent": [],
            "strategy_adjustments": [],
            "performance_history": []
        }
    
    def _save_state(self):
        """Save partner state to file."""
        with open(self.state_file, 'w') as f:
            json.dump(self.state, f, indent=2)
    
    def analyze_situation(self, analytics: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze current situation and adapt strategy.
        Acts like a smart business partner who understands the context.
        """
        logger.info("🤖 Intelligent Partner: Analyzing current situation...")
        
        # Update state with latest analytics
        self.state["total_videos_created"] = analytics.get("video_count", 0)
        self.state["total_views"] = analytics.get("views", 0)
        self.state["total_watch_hours"] = analytics.get("watch_hours", 0)
        self.state["subscribers"] = analytics.get("subscribers", 0)
        self.state["last_check"] = datetime.now().isoformat()
        
        # Analyze and adapt
        adaptations = {
            "content_strategy": self._adapt_content_strategy(analytics),
            "posting_frequency": self._adapt_posting_frequency(analytics),
            "video_length": self._adapt_video_length(analytics),
            "monetization_status": self._check_monetization_eligibility(analytics),
            "revenue_management": self._manage_revenue(analytics),
            "notifications": self._generate_notifications(analytics)
        }
        
        self._save_state()
        return adaptations
    
    def _adapt_content_strategy(self, analytics: Dict[str, Any]) -> Dict[str, str]:
        """Adapt content strategy based on performance."""
        views = analytics.get("views", 0)
        engagement = analytics.get("engagement_rate", 0)
        
        if engagement > 0.08:  # High engagement
            strategy = "maintain_current"
            reason = "High engagement rate - current strategy is working excellently"
        elif engagement > 0.05:  # Good engagement
            strategy = "optimize_current"
            reason = "Good engagement - minor optimizations recommended"
        elif engagement > 0.02:  # Average engagement
            strategy = "diversify_content"
            reason = "Average engagement - trying new content types"
        else:  # Low engagement
            strategy = "pivot_strategy"
            reason = "Low engagement - major strategy change needed"
        
        logger.info(f"📊 Content Strategy: {strategy} - {reason}")
        return {"strategy": strategy, "reason": reason}
    
    def _adapt_posting_frequency(self, analytics: Dict[str, Any]) -> Dict[str, Any]:
        """Adapt posting frequency based on performance."""
        views_per_video = analytics.get("avg_views_per_video", 0)
        
        if views_per_video > 10000:
            frequency = "increase"
            recommendation = "5-6 videos per day"
            reason = "High views per video - scale up production"
        elif views_per_video > 5000:
            frequency = "maintain"
            recommendation = "3-4 videos per day"
            reason = "Good performance - maintain current pace"
        elif views_per_video > 1000:
            frequency = "optimize"
            recommendation = "3 videos per day with better quality"
            reason = "Focus on quality over quantity"
        else:
            frequency = "reduce_and_improve"
            recommendation = "2 videos per day, higher quality"
            reason = "Low views - improve quality before scaling"
        
        logger.info(f"📅 Posting Frequency: {frequency} - {recommendation}")
        return {
            "action": frequency,
            "recommendation": recommendation,
            "reason": reason
        }
    
    def _adapt_video_length(self, analytics: Dict[str, Any]) -> Dict[str, Any]:
        """Adapt video length based on watch time data."""
        avg_watch_time = analytics.get("avg_watch_time_seconds", 0)
        avg_video_length = analytics.get("avg_video_length_seconds", 60)
        
        retention_rate = (avg_watch_time / avg_video_length) if avg_video_length > 0 else 0
        
        if retention_rate > 0.7:  # High retention
            recommendation = "increase_length"
            target_length = "3-10 minutes"
            reason = "High retention - viewers want longer content"
        elif retention_rate > 0.5:  # Good retention
            recommendation = "maintain_length"
            target_length = "1-5 minutes"
            reason = "Good retention - current length is optimal"
        elif retention_rate > 0.3:  # Average retention
            recommendation = "optimize_hooks"
            target_length = "30-90 seconds"
            reason = "Average retention - improve hooks and pacing"
        else:  # Low retention
            recommendation = "shorten_videos"
            target_length = "15-45 seconds"
            reason = "Low retention - make content more engaging and shorter"
        
        logger.info(f"⏱️  Video Length: {recommendation} - {target_length}")
        return {
            "action": recommendation,
            "target_length": target_length,
            "reason": reason,
            "current_retention": f"{retention_rate*100:.1f}%"
        }
    
    def _check_monetization_eligibility(self, analytics: Dict[str, Any]) -> Dict[str, Any]:
        """Check if channel is eligible for monetization."""
        subscribers = analytics.get("subscribers", 0)
        watch_hours = analytics.get("watch_hours", 0)
        
        # YouTube Partner Program requirements
        subs_required = 1000
        watch_hours_required = 4000
        
        subs_progress = (subscribers / subs_required) * 100
        watch_hours_progress = (watch_hours / watch_hours_required) * 100
        
        eligible = subscribers >= subs_required and watch_hours >= watch_hours_required
        
        if eligible and not self.state["monetization_enabled"]:
            logger.success("🎉 MONETIZATION ELIGIBLE! Channel meets all requirements!")
            self._send_notification("monetization_eligible", {
                "subscribers": subscribers,
                "watch_hours": watch_hours
            })
        
        return {
            "eligible": eligible,
            "subscribers": subscribers,
            "subscribers_needed": max(0, subs_required - subscribers),
            "subscribers_progress": f"{subs_progress:.1f}%",
            "watch_hours": watch_hours,
            "watch_hours_needed": max(0, watch_hours_required - watch_hours),
            "watch_hours_progress": f"{watch_hours_progress:.1f}%",
            "estimated_days_to_eligibility": self._estimate_days_to_monetization(analytics)
        }
    
    def _estimate_days_to_monetization(self, analytics: Dict[str, Any]) -> int:
        """Estimate days until monetization eligibility."""
        # Calculate growth rate from history
        if len(self.state.get("performance_history", [])) < 2:
            return 90  # Default estimate
        
        history = self.state["performance_history"]
        recent = history[-7:]  # Last 7 days
        
        if len(recent) < 2:
            return 90
        
        # Calculate average daily growth
        subs_growth = (recent[-1]["subscribers"] - recent[0]["subscribers"]) / len(recent)
        watch_hours_growth = (recent[-1]["watch_hours"] - recent[0]["watch_hours"]) / len(recent)
        
        # Calculate days needed
        subs_needed = max(0, 1000 - analytics.get("subscribers", 0))
        watch_hours_needed = max(0, 4000 - analytics.get("watch_hours", 0))
        
        days_for_subs = subs_needed / subs_growth if subs_growth > 0 else 999
        days_for_watch_hours = watch_hours_needed / watch_hours_growth if watch_hours_growth > 0 else 999
        
        return int(max(days_for_subs, days_for_watch_hours))
    
    def _manage_revenue(self, analytics: Dict[str, Any]) -> Dict[str, Any]:
        """Manage revenue and payment setup."""
        estimated_revenue = analytics.get("estimated_revenue", 0)
        self.state["estimated_revenue"] = estimated_revenue
        
        # Check if payment threshold is reached
        payment_threshold = 100  # $100 minimum payout
        
        if estimated_revenue >= payment_threshold and not self.state["bank_details_provided"]:
            logger.warning("💰 PAYMENT THRESHOLD REACHED! Bank details needed!")
            self._send_notification("bank_details_needed", {
                "estimated_revenue": estimated_revenue,
                "threshold": payment_threshold
            })
            
            return {
                "status": "bank_details_needed",
                "estimated_revenue": estimated_revenue,
                "threshold": payment_threshold,
                "message": "🏦 URGENT: Provide bank details to receive payments!",
                "action_required": True
            }
        elif estimated_revenue >= payment_threshold:
            return {
                "status": "ready_for_payment",
                "estimated_revenue": estimated_revenue,
                "message": "✅ Payment setup complete. Revenue will be transferred automatically.",
                "action_required": False
            }
        else:
            return {
                "status": "accumulating",
                "estimated_revenue": estimated_revenue,
                "threshold": payment_threshold,
                "remaining": payment_threshold - estimated_revenue,
                "message": f"💵 ${estimated_revenue:.2f} earned. ${payment_threshold - estimated_revenue:.2f} until payout.",
                "action_required": False
            }
    
    def _generate_notifications(self, analytics: Dict[str, Any]) -> list:
        """Generate intelligent notifications based on situation."""
        notifications = []
        
        # Milestone notifications
        subscribers = analytics.get("subscribers", 0)
        milestones = [100, 500, 1000, 5000, 10000, 50000, 100000]
        
        for milestone in milestones:
            if subscribers >= milestone and f"milestone_{milestone}" not in self.state["notifications_sent"]:
                notifications.append({
                    "type": "milestone",
                    "title": f"🎉 {milestone:,} Subscribers Milestone!",
                    "message": f"Congratulations! Your channel has reached {milestone:,} subscribers!",
                    "priority": "high"
                })
                self.state["notifications_sent"].append(f"milestone_{milestone}")
        
        # Performance notifications
        views = analytics.get("views", 0)
        if views > 100000 and "100k_views" not in self.state["notifications_sent"]:
            notifications.append({
                "type": "achievement",
                "title": "🚀 100K Views Achieved!",
                "message": "Your content has been viewed over 100,000 times!",
                "priority": "high"
            })
            self.state["notifications_sent"].append("100k_views")
        
        return notifications
    
    def _send_notification(self, notification_type: str, data: Dict[str, Any]):
        """Send notification (can be extended to email, SMS, etc.)."""
        notification = {
            "type": notification_type,
            "timestamp": datetime.now().isoformat(),
            "data": data
        }
        
        # Log notification
        logger.info(f"📬 Notification: {notification_type}")
        logger.info(f"   Data: {json.dumps(data, indent=2)}")
        
        # Save to state
        if "notifications" not in self.state:
            self.state["notifications"] = []
        self.state["notifications"].append(notification)
        
        # Create notification file for GitHub Actions
        notification_file = f"notifications/{notification_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        os.makedirs("notifications", exist_ok=True)
        with open(notification_file, 'w') as f:
            json.dump(notification, f, indent=2)
    
    def get_partner_report(self) -> str:
        """Generate a human-like partner report."""
        report = f"""
╔══════════════════════════════════════════════════════════════╗
║           🤖 YOUR INTELLIGENT BUSINESS PARTNER               ║
╚══════════════════════════════════════════════════════════════╝

Hey! Here's what I've been managing for you:

📊 CHANNEL STATUS:
   • Videos Created: {self.state['total_videos_created']}
   • Total Views: {self.state['total_views']:,}
   • Watch Hours: {self.state['total_watch_hours']:,.1f}
   • Subscribers: {self.state['subscribers']:,}

💰 REVENUE STATUS:
   • Estimated Earnings: ${self.state['estimated_revenue']:.2f}
   • Monetization: {'✅ Enabled' if self.state['monetization_enabled'] else '⏳ Working on it'}
   • Bank Details: {'✅ Provided' if self.state['bank_details_provided'] else '⚠️  Needed when threshold reached'}

🎯 WHAT I'M DOING FOR YOU:
   • Automatically creating viral content daily
   • Optimizing video length based on retention
   • Adjusting posting frequency for maximum growth
   • Monitoring monetization eligibility
   • Managing revenue and payments
   • Adapting strategy based on performance

🚀 NEXT ACTIONS:
   • Continue automated content creation
   • Monitor performance metrics
   • Optimize based on analytics
   • Scale up when performance improves

💡 PARTNER INSIGHTS:
   I'm constantly analyzing your channel's performance and adapting
   the strategy to maximize your earnings. Think of me as your 24/7
   business partner who never sleeps and always optimizes!

Last Updated: {self.state.get('last_check', 'Never')}
"""
        return report

# Made with Bob
