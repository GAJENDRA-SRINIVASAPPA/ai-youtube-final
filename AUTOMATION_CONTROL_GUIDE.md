# 🎛️ AUTOMATION CONTROL GUIDE

Complete guide to controlling your YouTube automation system.

---

## 🎯 YOU HAVE FULL CONTROL

Your automation runs automatically, but you can pause, resume, or adjust it anytime!

---

## 🔴 HOW TO PAUSE AUTOMATION

### Method 1: Disable All Actions (Recommended)
1. Visit: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/settings/actions
2. Select: **"Disable actions"**
3. Click: **"Save"**
4. ✅ All automation stops immediately

### Method 2: Disable Specific Workflow
1. Visit: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions/workflows
2. Click on: **"YouTube Content Automation"**
3. Click: **"..." menu** (top right)
4. Select: **"Disable workflow"**
5. ✅ Only video uploads stop (weekly reports continue)

### Method 3: Pause for Specific Duration
**Example: Pause for 1 week**
1. Disable actions (Method 1)
2. Set calendar reminder for 1 week
3. Re-enable when reminder triggers

**Example: Pause for 1 month**
1. Disable actions (Method 1)
2. Set calendar reminder for 1 month
3. Re-enable when reminder triggers

---

## 🟢 HOW TO RESUME AUTOMATION

### Resume All Automation
1. Visit: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/settings/actions
2. Select: **"Allow all actions and reusable workflows"**
3. Click: **"Save"**
4. ✅ Automation resumes at next scheduled time

### Resume Specific Workflow
1. Visit: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions/workflows
2. Click on: **"YouTube Content Automation"**
3. Click: **"..." menu** (top right)
4. Select: **"Enable workflow"**
5. ✅ Video uploads resume at next scheduled time

---

## ⏰ HOW TO ADJUST SCHEDULE

### Change Upload Frequency

**Current Schedule:** 3x daily (9 AM, 3 PM, 9 PM IST)

#### Option 1: Upload 1x Daily (9 AM IST only)
1. Edit: `.github/workflows/youtube-automation.yml`
2. Find line: `- cron: '30 3,9,15 * * *'`
3. Change to: `- cron: '30 3 * * *'`
4. Commit and push changes

#### Option 2: Upload 2x Daily (9 AM, 9 PM IST)
1. Edit: `.github/workflows/youtube-automation.yml`
2. Find line: `- cron: '30 3,9,15 * * *'`
3. Change to: `- cron: '30 3,15 * * *'`
4. Commit and push changes

#### Option 3: Upload 6x Daily (Every 4 hours)
1. Edit: `.github/workflows/youtube-automation.yml`
2. Find line: `- cron: '30 3,9,15 * * *'`
3. Change to: `- cron: '30 */4 * * *'`
4. Commit and push changes

### Cron Schedule Reference
```
'30 3 * * *'        = 9:00 AM IST daily
'30 3,15 * * *'     = 9:00 AM, 9:00 PM IST daily
'30 3,9,15 * * *'   = 9:00 AM, 3:00 PM, 9:00 PM IST daily
'30 */4 * * *'      = Every 4 hours
'30 */6 * * *'      = Every 6 hours
'0 3 * * 1,3,5'     = 9:00 AM IST on Mon, Wed, Fri only
```

---

## 🛑 EMERGENCY STOP

### Immediately Stop All Automation
1. Visit: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/settings/actions
2. Select: **"Disable actions"**
3. Click: **"Save"**
4. ✅ All scheduled runs cancelled immediately
5. ✅ Currently running workflows will complete but no new ones start

### Cancel Running Workflow
1. Visit: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions
2. Find the running workflow (yellow circle)
3. Click on it
4. Click: **"Cancel workflow"**
5. ✅ Workflow stops immediately

---

## 📊 MONITORING & CONTROL

### View All Workflow Runs
**URL:** https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions

**What you'll see:**
- ✅ Successful runs (green checkmark)
- ❌ Failed runs (red X)
- ⏳ Running workflows (yellow circle)
- 🔵 Queued workflows (blue dot)

### View Specific Workflow
**URL:** https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions/workflows

**Available Workflows:**
1. **YouTube Content Automation** - Daily video uploads
2. **Weekly Analytics Report** - Sunday reports

### View Workflow Logs
1. Visit: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions
2. Click on any workflow run
3. Click on job name (e.g., "generate-and-upload")
4. View detailed logs of what happened

---

## 🎛️ ADVANCED CONTROLS

### Manual Trigger (Run Now)
1. Visit: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions
2. Click: **"YouTube Content Automation"**
3. Click: **"Run workflow"** button (top right)
4. Select branch: **main**
5. Click: **"Run workflow"**
6. ✅ Video generates and uploads immediately

### Change Video Length
Edit `config.json`:
```json
{
  "video_length": {
    "min": 300,  // 5 minutes
    "max": 1200  // 20 minutes
  }
}
```

### Change Content Categories
Edit `config.json`:
```json
{
  "content_categories": [
    {"name": "technology", "enabled": true},
    {"name": "business", "enabled": true},
    {"name": "science", "enabled": false}
  ]
}
```

### Change AI Provider
Edit `config.json`:
```json
{
  "ai_provider": "groq"  // Options: groq, ollama, huggingface, openai
}
```

---

## 📧 WEEKLY EMAIL CONTROLS

Every Sunday at 10:00 AM IST, you'll receive an email with:

### Included Control Links:
- 🔴 **Pause Automation** - Direct link to disable actions
- 🟢 **Resume Automation** - Direct link to enable actions
- 📊 **View Workflows** - See all automation activity
- ⚙️ **Settings** - Adjust automation settings

### Email Actions:
1. **Review Performance** - Check views, engagement, revenue
2. **Read AI Recommendations** - See what the AI suggests
3. **Control Automation** - Use provided links to pause/resume
4. **Monitor Health** - Check system status

---

## 🔧 TROUBLESHOOTING

### Automation Not Running?
1. Check if actions are enabled: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/settings/actions
2. Verify workflow is enabled: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions/workflows
3. Check for failed runs: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions

### Videos Not Uploading?
1. Check workflow logs for errors
2. Verify GitHub Secrets are set: `gh secret list`
3. Check OAuth token is valid (re-run `python oauth_only.py` if needed)

### Want to Change Something?
1. **Schedule:** Edit `.github/workflows/youtube-automation.yml`
2. **Content:** Edit `config.json`
3. **AI Provider:** Edit `config.json`
4. **Email:** Edit `src/analytics_agent.py`

---

## 📱 QUICK REFERENCE

### Essential URLs (Bookmark These!)

| Action | URL |
|--------|-----|
| Control Settings | https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/settings/actions |
| View Workflows | https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions/workflows |
| View Runs | https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions |
| Repository | https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation |
| YouTube Studio | https://studio.youtube.com/channel/UC76iyowuIr134_o-kJJPd6g/videos |

### Quick Commands

```bash
# View secrets
gh secret list

# Disable workflow
gh workflow disable youtube-automation.yml

# Enable workflow
gh workflow enable youtube-automation.yml

# Run workflow manually
gh workflow run youtube-automation.yml

# View workflow runs
gh run list
```

---

## 🎯 COMMON SCENARIOS

### Scenario 1: Going on Vacation (2 weeks)
1. Disable actions before leaving
2. Set phone reminder for return date
3. Re-enable when back

### Scenario 2: Testing New Content Strategy
1. Pause automation
2. Manually upload test videos
3. Analyze performance
4. Resume automation with new strategy

### Scenario 3: Channel Reached Monetization
1. Keep automation running
2. Monitor revenue in weekly emails
3. Adjust strategy based on earnings

### Scenario 4: Want to Slow Down
1. Change schedule to 1x or 2x daily
2. Keep automation running
3. Less content, same quality

### Scenario 5: Want to Speed Up
1. Change schedule to 6x daily
2. Monitor for quality issues
3. Adjust if needed

---

## 💡 BEST PRACTICES

### ✅ DO:
- Check weekly email reports
- Monitor workflow runs occasionally
- Pause if you see quality issues
- Adjust schedule based on performance
- Keep OAuth token updated

### ❌ DON'T:
- Delete GitHub Secrets (automation will fail)
- Disable actions without setting reminder
- Ignore failed workflow runs
- Change schedule too frequently
- Forget to re-enable after pausing

---

## 🎊 YOU'RE IN CONTROL!

Remember: This is YOUR automation. You can:
- ✅ Pause anytime
- ✅ Resume anytime
- ✅ Adjust schedule
- ✅ Change content
- ✅ Monitor everything
- ✅ Stop completely if needed

**The automation works FOR you, not the other way around!** 🎛️

---

*Last Updated: April 1, 2026*
*Status: Full Control Enabled*