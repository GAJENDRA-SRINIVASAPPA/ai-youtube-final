# 🔐 API Keys & Secrets Guide

**Complete guide for managing your API keys and secrets**

---

## 📍 Where to Add Your API Keys

You have **3 options** for adding API keys:

### Option 1: .env File (RECOMMENDED - Most Secure)

**File:** `.env` (in project root)

**Steps:**
1. Copy the example file:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` in a text editor

3. Fill in your API keys:
   ```bash
   # Required
   OPENAI_API_KEY=sk-proj-YOUR_ACTUAL_KEY_HERE
   YOUTUBE_CHANNEL_ID=UC76iyowuIr134_o-kJJPd6g
   
   # Optional
   NEWS_API_KEY=your_newsapi_key_here
   PEXELS_API_KEY=your_pexels_key_here
   ELEVENLABS_API_KEY=your_elevenlabs_key_here
   ```

4. Save the file

**✅ Advantages:**
- Most secure (never committed to Git)
- Easy to update
- Separate from code
- Works automatically

---

### Option 2: config.json File

**File:** `config.json` (in project root)

**Steps:**
1. Copy the example file:
   ```bash
   cp config.example.json config.json
   ```

2. Open `config.json` in a text editor

3. Add your API keys:
   ```json
   {
     "youtube": {
       "channel_id": "UC76iyowuIr134_o-kJJPd6g"
     },
     "openai": {
       "api_key": "sk-proj-YOUR_KEY_HERE"
     },
     "news_api": {
       "api_key": "YOUR_NEWSAPI_KEY"
     },
     "pexels": {
       "api_key": "YOUR_PEXELS_KEY"
     }
   }
   ```

4. Save the file

**⚠️ Note:** This file is also in .gitignore (won't be committed)

---

### Option 3: GitHub Secrets (For Deployment)

**Location:** GitHub Repository → Settings → Secrets and variables → Actions

**Steps:**
1. Go to your repository on GitHub
2. Click "Settings" (top menu)
3. Click "Secrets and variables" → "Actions" (left sidebar)
4. Click "New repository secret"
5. Add each secret:

**Required Secrets:**

| Secret Name | Value | Where to Get |
|------------|-------|--------------|
| `OPENAI_API_KEY` | sk-proj-... | https://platform.openai.com/api-keys |
| `YOUTUBE_CHANNEL_ID` | UC76iyowuIr134_o-kJJPd6g | YouTube Studio → Settings |
| `OAUTH_CREDENTIALS` | {entire JSON} | Google Cloud Console |

**Optional Secrets:**

| Secret Name | Value | Where to Get |
|------------|-------|--------------|
| `NEWS_API_KEY` | your_key | https://newsapi.org/register |
| `PEXELS_API_KEY` | your_key | https://www.pexels.com/api/ |
| `ELEVENLABS_API_KEY` | your_key | https://elevenlabs.io/ |

---

## 🔑 How to Get Each API Key

### 1. OpenAI API Key (REQUIRED)

**What it does:** Generates viral scripts with AI

**Steps:**
1. Go to: https://platform.openai.com/signup
2. Sign up or log in
3. Click your profile (top right) → "View API keys"
4. Click "Create new secret key"
5. Name it: "YouTube Automation"
6. **Copy the key** (starts with `sk-proj-...`)
7. Paste it in `.env` file:
   ```bash
   OPENAI_API_KEY=sk-proj-YOUR_KEY_HERE
   ```

**Cost:** ~$0.01-0.05 per video

---

### 2. YouTube Channel ID (REQUIRED)

**What it does:** Identifies your YouTube channel

**Steps:**
1. Go to: https://studio.youtube.com/
2. Click "Settings" (bottom left)
3. Click "Channel" → "Advanced settings"
4. Copy your Channel ID
5. Paste it in `.env` file:
   ```bash
   YOUTUBE_CHANNEL_ID=UC76iyowuIr134_o-kJJPd6g
   ```

**Cost:** FREE

---

### 3. YouTube OAuth Credentials (REQUIRED)

**What it does:** Allows uploading videos to your channel

**Steps:**
1. Go to: https://console.cloud.google.com/
2. Create new project: "YouTube Automation"
3. Enable "YouTube Data API v3"
4. Create OAuth 2.0 Client ID (Desktop app)
5. Download JSON file
6. Rename to: `client_secrets.json`
7. Place in project root folder

**Detailed steps:** See DEPLOYMENT_GUIDE.md

**Cost:** FREE

---

### 4. NewsAPI Key (OPTIONAL)

**What it does:** Gets trending news topics

**Steps:**
1. Go to: https://newsapi.org/register
2. Sign up (free)
3. Verify email
4. Copy your API key
5. Paste it in `.env` file:
   ```bash
   NEWS_API_KEY=your_key_here
   ```

**Free tier:** 100 requests/day

---

### 5. Pexels API Key (OPTIONAL)

**What it does:** Downloads free stock videos

**Steps:**
1. Go to: https://www.pexels.com/api/
2. Click "Get Started"
3. Sign up (free)
4. Copy your API key
5. Paste it in `.env` file:
   ```bash
   PEXELS_API_KEY=your_key_here
   ```

**Free tier:** 200 requests/hour

---

### 6. ElevenLabs API Key (OPTIONAL)

**What it does:** Premium voice quality (better than free gTTS)

**Steps:**
1. Go to: https://elevenlabs.io/
2. Sign up
3. Go to Profile → API Keys
4. Copy your API key
5. Paste it in `.env` file:
   ```bash
   ELEVENLABS_API_KEY=your_key_here
   ELEVENLABS_VOICE_ID=21m00Tcm4TlvDq8ikWAM
   ```

**Free tier:** 10,000 characters/month

**Note:** System works fine with free gTTS, this is just for better quality.

---

## 🛡️ Security Best Practices

### DO ✅

1. **Use .env file** for local development
2. **Use GitHub Secrets** for deployment
3. **Keep backups** in a secure location (password manager)
4. **Rotate keys** periodically (every 3-6 months)
5. **Use different keys** for dev/prod if possible
6. **Check .gitignore** includes .env

### DON'T ❌

1. **Never commit** .env or config.json to Git
2. **Never share** API keys publicly
3. **Never post** keys in issues or forums
4. **Never hardcode** keys in source code
5. **Never use** production keys for testing
6. **Never reuse** keys across projects

---

## 🔍 Verify Your Setup

### Check if .env is working:

```bash
# Run this command
python3 -c "from dotenv import load_dotenv; import os; load_dotenv(); print('OpenAI Key:', 'Found' if os.getenv('OPENAI_API_KEY') else 'Not Found')"
```

**Expected output:**
```
OpenAI Key: Found
```

### Check if config.json is working:

```bash
# Run this command
python3 -c "from src.config_loader import get_config; config = get_config(); print('Config loaded successfully')"
```

**Expected output:**
```
✓ Loaded OPENAI_API_KEY from environment
✓ Loaded YOUTUBE_CHANNEL_ID from environment
Configuration loaded successfully
```

---

## 📋 Quick Setup Checklist

- [ ] Created `.env` file from `.env.example`
- [ ] Added `OPENAI_API_KEY` to `.env`
- [ ] Added `YOUTUBE_CHANNEL_ID` to `.env`
- [ ] Downloaded `client_secrets.json` from Google Cloud
- [ ] Placed `client_secrets.json` in project root
- [ ] (Optional) Added `NEWS_API_KEY` to `.env`
- [ ] (Optional) Added `PEXELS_API_KEY` to `.env`
- [ ] (Optional) Added `ELEVENLABS_API_KEY` to `.env`
- [ ] Verified `.env` is in `.gitignore`
- [ ] Tested with `python3 main.py`

---

## 🚨 What If I Accidentally Exposed My Keys?

### If you committed keys to Git:

1. **Immediately revoke** the exposed keys:
   - OpenAI: Delete key in dashboard
   - NewsAPI: Regenerate key
   - Pexels: Regenerate key

2. **Generate new keys**

3. **Update your .env file**

4. **Remove from Git history:**
   ```bash
   # Use BFG Repo-Cleaner or git filter-branch
   # Or make repository private and create new one
   ```

### If you shared keys publicly:

1. **Revoke immediately**
2. **Generate new keys**
3. **Update everywhere** (local + GitHub Secrets)
4. **Monitor usage** for any unauthorized access

---

## 💰 Cost Breakdown

**Monthly costs for 90 videos (3/day):**

| Service | Free Tier | Cost |
|---------|-----------|------|
| OpenAI API | $5 credit | $1-5/month |
| NewsAPI | 100 req/day | FREE |
| Pexels | 200 req/hour | FREE |
| ElevenLabs | 10K chars/month | FREE |
| GitHub Actions | 2000 min/month | FREE |
| **Total** | | **$1-5/month** |

---

## 📞 Need Help?

**Common Issues:**

1. **"API key not found"**
   - Check .env file exists
   - Check key is spelled correctly
   - Check no extra spaces

2. **"Invalid API key"**
   - Verify key is correct
   - Check key hasn't expired
   - Regenerate if needed

3. **"Permission denied"**
   - Check OAuth credentials
   - Re-authorize if needed
   - Verify channel permissions

**Still stuck?**
- Check logs in `logs/` folder
- Read DEPLOYMENT_GUIDE.md
- Review error messages carefully

---

## 🎯 Quick Start Commands

```bash
# 1. Setup (one-time)
./setup.sh

# 2. Add your keys to .env
nano .env

# 3. Test locally
python3 main.py

# 4. Deploy to GitHub
git push origin main
```

---

**Your API keys are the heart of the system. Keep them safe! 🔐**