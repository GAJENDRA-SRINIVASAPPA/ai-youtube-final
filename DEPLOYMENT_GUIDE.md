# 🚀 Complete Deployment Guide

**Step-by-step instructions to deploy your YouTube automation system**

---

## 📋 Prerequisites Checklist

Before starting, make sure you have:
- [ ] GitHub account
- [ ] Google account
- [ ] YouTube channel created
- [ ] Credit card (for API verification - won't be charged)

---

## STEP 1: Get API Keys (15 minutes)

### 1.1 OpenAI API Key (REQUIRED)

**What it does:** Generates viral scripts with AI

**How to get it:**

1. Go to: https://platform.openai.com/signup
2. Sign up / Log in
3. Click your profile (top right) → "View API keys"
4. Click "Create new secret key"
5. Name it: "YouTube Automation"
6. **COPY THE KEY** (starts with `sk-proj-...`)
7. Save it somewhere safe (you'll need it later)

**Cost:** ~$0.01-0.05 per video (very cheap!)

---

### 1.2 YouTube OAuth Credentials (REQUIRED)

**What it does:** Allows uploading videos to your channel

**How to get it:**

1. Go to: https://console.cloud.google.com/
2. Click "Select a project" → "New Project"
3. Name: "YouTube Automation"
4. Click "Create"

5. **Enable YouTube Data API v3:**
   - In search bar, type "YouTube Data API v3"
   - Click on it
   - Click "Enable"

6. **Create OAuth Credentials:**
   - Go to: "APIs & Services" → "Credentials"
   - Click "Create Credentials" → "OAuth client ID"
   
7. **Configure OAuth Consent Screen** (if prompted):
   - User Type: "External"
   - Click "Create"
   - App name: "YouTube Automation"
   - User support email: Your email
   - Developer contact: Your email
   - Click "Save and Continue"
   - Scopes: Click "Add or Remove Scopes"
     - Search and add: `../auth/youtube.upload`
     - Search and add: `../auth/youtube.force-ssl`
   - Click "Save and Continue"
   - Test users: Add your email
   - Click "Save and Continue"

8. **Back to Create OAuth Client ID:**
   - Application type: "Desktop app"
   - Name: "YouTube Automation"
   - Click "Create"

9. **Download Credentials:**
   - Click "Download JSON"
   - Save the file (you'll need it later)

---

### 1.3 NewsAPI Key (OPTIONAL - Recommended)

**What it does:** Gets trending news topics

**How to get it:**

1. Go to: https://newsapi.org/register
2. Sign up (free)
3. Verify email
4. Copy your API key
5. **Free tier:** 100 requests/day (enough for this system)

---

### 1.4 Pexels API Key (OPTIONAL - Recommended)

**What it does:** Downloads free stock videos

**How to get it:**

1. Go to: https://www.pexels.com/api/
2. Click "Get Started"
3. Sign up (free)
4. Copy your API key
5. **Free tier:** 200 requests/hour (plenty!)

---

### 1.5 ElevenLabs API Key (OPTIONAL - Premium Voice)

**What it does:** Better voice quality than free gTTS

**How to get it:**

1. Go to: https://elevenlabs.io/
2. Sign up
3. Go to Profile → API Keys
4. Copy your API key
5. **Free tier:** 10,000 characters/month

**Note:** System works fine with free gTTS, this is just for better quality.

---

## STEP 2: Setup Locally (10 minutes)

### 2.1 Clone Repository

```bash
# Open terminal and run:
cd ~/Documents
git clone https://github.com/YOUR_USERNAME/Automate-Youtube.git
cd Automate-Youtube
```

### 2.2 Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt

# Install FFmpeg (for video processing)
# On Mac:
brew install ffmpeg

# On Ubuntu/Debian:
sudo apt-get install ffmpeg

# On Windows:
# Download from: https://ffmpeg.org/download.html
```

### 2.3 Create Configuration File

```bash
# Copy example config
cp config.example.json config.json
```

### 2.4 Edit Configuration

Open `config.json` in a text editor and add your API keys:

```json
{
  "youtube": {
    "channel_id": "UC76iyowuIr134_o-kJJPd6g",  // Your channel ID
    "oauth_credentials_file": "client_secrets.json"
  },
  "openai": {
    "api_key": "sk-proj-YOUR_KEY_HERE",  // ← Paste OpenAI key here
    "model": "gpt-4o-mini"
  },
  "news_api": {
    "api_key": "YOUR_NEWSAPI_KEY_HERE"  // ← Paste NewsAPI key here (optional)
  },
  "pexels": {
    "api_key": "YOUR_PEXELS_KEY_HERE"  // ← Paste Pexels key here (optional)
  },
  "elevenlabs": {
    "api_key": "YOUR_ELEVENLABS_KEY",  // ← Optional
    "voice_id": "21m00Tcm4TlvDq8ikWAM"
  },
  // ... rest of config stays the same
}
```

### 2.5 Add OAuth Credentials

1. Take the JSON file you downloaded from Google Cloud
2. Rename it to: `client_secrets.json`
3. Put it in the project root folder (same folder as `config.json`)

### 2.6 Test Run

```bash
# Run the automation
python main.py
```

**What happens:**
1. Browser opens for YouTube authorization
2. Log in to your Google account
3. Click "Allow" to grant permissions
4. System generates and saves videos to `output/` folder

**Check output:**
```bash
ls output/
# You should see .mp4 files and .json metadata files
```

---

## STEP 3: Deploy to GitHub Actions (10 minutes)

### 3.1 Create GitHub Repository

1. Go to: https://github.com/new
2. Repository name: `Automate-Youtube`
3. Description: "YouTube Viral Content Automation"
4. **Private** (recommended for security)
5. Click "Create repository"

### 3.2 Push Code to GitHub

```bash
# In your project folder:
git init
git add .
git commit -m "Initial commit - YouTube automation system"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Automate-Youtube.git
git push -u origin main
```

### 3.3 Add GitHub Secrets

**This is where you add your API keys for GitHub Actions:**

1. Go to your repository on GitHub
2. Click "Settings" (top menu)
3. Click "Secrets and variables" → "Actions" (left sidebar)
4. Click "New repository secret"

**Add these secrets one by one:**

#### Secret 1: YOUTUBE_CHANNEL_ID
- Name: `YOUTUBE_CHANNEL_ID`
- Value: `UC76iyowuIr134_o-kJJPd6g`
- Click "Add secret"

#### Secret 2: OPENAI_API_KEY
- Name: `OPENAI_API_KEY`
- Value: `sk-proj-YOUR_ACTUAL_KEY_HERE`
- Click "Add secret"

#### Secret 3: OAUTH_CREDENTIALS
- Name: `OAUTH_CREDENTIALS`
- Value: **Entire contents of `client_secrets.json` file**
  ```bash
  # To get the content:
  cat client_secrets.json
  # Copy everything and paste as secret value
  ```
- Click "Add secret"

#### Secret 4: NEWS_API_KEY (Optional)
- Name: `NEWS_API_KEY`
- Value: Your NewsAPI key
- Click "Add secret"

#### Secret 5: PEXELS_API_KEY (Optional)
- Name: `PEXELS_API_KEY`
- Value: Your Pexels API key
- Click "Add secret"

#### Secret 6: ELEVENLABS_API_KEY (Optional)
- Name: `ELEVENLABS_API_KEY`
- Value: Your ElevenLabs API key
- Click "Add secret"

**Your secrets page should look like this:**
```
YOUTUBE_CHANNEL_ID     ••••••••••••••••
OPENAI_API_KEY         ••••••••••••••••
OAUTH_CREDENTIALS      ••••••••••••••••
NEWS_API_KEY           ••••••••••••••••
PEXELS_API_KEY         ••••••••••••••••
ELEVENLABS_API_KEY     ••••••••••••••••
```

### 3.4 Enable GitHub Actions

1. Go to "Actions" tab in your repository
2. Click "I understand my workflows, go ahead and enable them"

### 3.5 Test Manual Run

1. Click "YouTube Viral Content Automation" workflow
2. Click "Run workflow" dropdown
3. Select "main" branch
4. Click "Run workflow" button

**What happens:**
- Workflow starts running
- Takes ~15-20 minutes
- Generates 3 videos
- Uploads to your YouTube channel

**Monitor progress:**
- Click on the running workflow
- Click "generate-and-upload" job
- Watch logs in real-time

---

## STEP 4: Verify Deployment (5 minutes)

### 4.1 Check Workflow Status

1. Go to "Actions" tab
2. Latest run should show green checkmark ✅
3. If red ❌, click on it to see error logs

### 4.2 Check YouTube Channel

1. Go to: https://studio.youtube.com/
2. Click "Content" (left sidebar)
3. You should see 3 new videos uploaded!

### 4.3 Check Logs

1. In GitHub Actions, click on completed workflow
2. Scroll down to "Artifacts"
3. Download "automation-logs"
4. Unzip and read logs

---

## STEP 5: Customize Schedule (Optional)

### 5.1 Change Posting Times

Edit `.github/workflows/youtube-automation.yml`:

```yaml
on:
  schedule:
    # Current: 9 AM, 3 PM, 9 PM IST
    - cron: '30 3,9,15 * * *'
    
    # Change to your preferred times:
    # Daily at 6 PM IST:
    - cron: '30 12 * * *'
    
    # Twice daily (9 AM, 9 PM IST):
    - cron: '30 3,15 * * *'
```

**Cron format:** `minute hour day month weekday`
- Use https://crontab.guru/ to generate custom schedules

### 5.2 Change Number of Videos

Edit `config.json`:

```json
"scheduling": {
  "videos_per_day": 5,  // Change from 3 to 5
  "post_times_ist": ["09:00", "12:00", "15:00", "18:00", "21:00"]
}
```

### 5.3 Enable/Disable Categories

Edit `config.json`:

```json
"content_categories": [
  {
    "name": "global_news",
    "enabled": true  // Set to false to disable
  },
  {
    "name": "technology",
    "enabled": true
  }
]
```

---

## 📊 Monitoring & Maintenance

### Daily Checks

1. **Check GitHub Actions:**
   - Go to Actions tab
   - Verify workflows are running successfully

2. **Check YouTube Studio:**
   - Verify videos are uploading
   - Check views and engagement

3. **Check Logs:**
   - Download log artifacts
   - Look for any errors

### Weekly Tasks

1. **Review Performance:**
   - Which categories perform best?
   - Adjust enabled categories

2. **Update Configuration:**
   - Optimize based on data
   - Adjust posting times

3. **Check API Quotas:**
   - OpenAI usage
   - NewsAPI requests
   - Pexels downloads

### Monthly Tasks

1. **Update Dependencies:**
   ```bash
   pip install -r requirements.txt --upgrade
   ```

2. **Review Analytics:**
   - Total views
   - Subscriber growth
   - Revenue (if monetized)

3. **Optimize Strategy:**
   - Double down on what works
   - Experiment with new categories

---

## 🔧 Troubleshooting

### Issue: OAuth Authorization Failed

**Solution:**
```bash
# Delete old token
rm token.pickle

# Re-run authorization
python main.py
```

### Issue: API Quota Exceeded

**Solution:**
Edit `config.json`:
```json
"scheduling": {
  "videos_per_day": 1  // Reduce from 3 to 1
}
```

### Issue: Video Generation Failed

**Check logs:**
```bash
cat logs/automation_*.log | grep ERROR
```

**Common causes:**
- Missing API keys
- Invalid credentials
- Network issues
- FFmpeg not installed

### Issue: Upload Failed

**Solutions:**
1. Check OAuth credentials are valid
2. Verify channel has upload permissions
3. Check YouTube API quota
4. Re-authorize if needed

---

## 🎯 Success Checklist

After deployment, verify:

- [ ] GitHub Actions workflow runs successfully
- [ ] Videos appear in `output/` folder locally
- [ ] Videos upload to YouTube channel
- [ ] Thumbnails are generated
- [ ] Titles are optimized
- [ ] Descriptions include proper info
- [ ] Tags are relevant
- [ ] Schedule runs automatically
- [ ] Logs show no errors
- [ ] API quotas are within limits

---

## 🚀 You're Live!

Your automation is now running! Here's what happens:

**Every Day at 9 AM, 3 PM, 9 PM IST:**
1. GitHub Actions triggers
2. Fetches trending topics
3. Generates 3 viral scripts
4. Creates voice narration
5. Builds videos with stock footage
6. Adds subtitles
7. Generates titles and thumbnails
8. Uploads to YouTube
9. Cleans up temporary files

**Completely hands-free! 🎉**

---

## 📞 Need Help?

- **GitHub Issues:** Report bugs or ask questions
- **Logs:** Check `logs/` folder for detailed info
- **Documentation:** Read README.md for more details

---

**Congratulations! Your viral YouTube automation is now live! 🚀📹💰**