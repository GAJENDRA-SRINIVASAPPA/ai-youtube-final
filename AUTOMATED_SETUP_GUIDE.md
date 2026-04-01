 automated # 🚀 AUTOMATED SETUP GUIDE - 15 Minutes to Complete

## ✅ Current Status
- All code is complete and synced to main branch
- 12 core modules ready
- 8 documentation guides available
- 5 setup scripts created
- Secure GitHub Actions workflow configured

---

## 📋 STEP-BY-STEP AUTOMATED SETUP

### Step 1: Authenticate GitHub CLI (2 min)

**Terminal is already running `gh auth login`**

1. Look at Terminal 4 - it should show a URL and code
2. Open: https://github.com/login/device
3. Enter the code shown in terminal
4. Click "Authorize GitHub CLI"
5. Wait for "✓ Authentication complete" message

**If authentication completed, proceed to Step 2**

---

### Step 2: Run Automated Secrets Script (10 min)

```bash
cd /Users/gajendra/Documents/GitHub/Automate-Youtube
./add_all_secrets.sh
```

**The script will:**
1. ✅ Add GROQ_API_KEY automatically
2. ✅ Add PEXELS_API_KEY automatically
3. ✅ Add NEWS_API_KEY automatically
4. ✅ Add YOUTUBE_CHANNEL_ID automatically
5. ⚠️ Prompt you to rotate OAuth secret
6. ⚠️ Ask for new OAuth JSON
7. ⚠️ Guide token generation

**Follow the prompts carefully!**

---

### Step 3: OAuth Secret Rotation (5 min)

**When script prompts "Have you rotated the secret?"**

1. Open: https://console.cloud.google.com/apis/credentials?project=fast-metric-491914-e9
2. Click on: `1070465656061-3bnk4tv24917fdcusc4ismps6t5mhj7r`
3. Click "Add Secret" button
4. New secret is generated
5. **IMPORTANT:** Delete old secret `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`
6. Download new JSON file
7. Type `y` in terminal to continue

---

### Step 4: Paste OAuth JSON (1 min)

**When script asks "Paste the FULL JSON content":**

1. Open the downloaded JSON file
2. Copy entire content (Cmd+A, Cmd+C)
3. Paste in terminal (Cmd+V)
4. Press Ctrl+D to finish

---

### Step 5: Generate Token (5 min)

**When script asks "Have you generated token.pickle?"**

**Option A: Let script handle it**
- Type `n` 
- Script will guide you through token generation

**Option B: Generate manually**
```bash
# In a new terminal
cd /Users/gajendra/Documents/GitHub/Automate-Youtube
./setup_oauth_token.sh
```

**What happens:**
1. Browser opens automatically
2. Sign in with your YouTube account
3. Grant permissions
4. `token.pickle` file created
5. Script converts to base64 automatically

---

### Step 6: Verify Secrets (1 min)

**After script completes:**

1. Go to: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/settings/secrets/actions
2. Click "Repository secrets" tab
3. Verify you see:
   - ✅ GROQ_API_KEY
   - ✅ PEXELS_API_KEY
   - ✅ NEWS_API_KEY
   - ✅ YOUTUBE_CHANNEL_ID
   - ✅ YOUTUBE_OAUTH_CREDENTIALS
   - ✅ YOUTUBE_TOKEN_PICKLE

---

### Step 7: Enable GitHub Actions (1 min)

1. Go to: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/actions
2. Click "I understand my workflows, go ahead and enable them"
3. ✅ Actions enabled!

---

### Step 8: Test Workflow (2 min)

1. Click "YouTube Content Automation" workflow
2. Click "Run workflow" dropdown
3. Click "Run workflow" button
4. Watch the logs
5. ✅ First video should be generated and uploaded!

---

## 🎯 QUICK REFERENCE

### If Authentication Fails
```bash
# Try again
gh auth login --web
```

### If Script Fails
```bash
# Check GitHub CLI is authenticated
gh auth status

# Re-run script
./add_all_secrets.sh
```

### If Token Generation Fails
```bash
# Manual token generation
cd /Users/gajendra/Documents/GitHub/Automate-Youtube
cp config.example.json config.json
# Edit config.json with your API keys
pip install -r requirements.txt
python main.py
# Browser opens → Sign in → Grant permissions
base64 -i token.pickle
# Copy output and add as YOUTUBE_TOKEN_PICKLE secret
```

---

## 📊 EXPECTED TIMELINE

| Step | Task | Time |
|------|------|------|
| 1 | GitHub CLI auth | 2 min |
| 2 | Run script | 1 min |
| 3 | Rotate OAuth | 5 min |
| 4 | Paste JSON | 1 min |
| 5 | Generate token | 5 min |
| 6 | Verify secrets | 1 min |
| 7 | Enable Actions | 1 min |
| 8 | Test workflow | 2 min |
| **TOTAL** | **Complete setup** | **~15 min** |

---

## ✅ SUCCESS INDICATORS

After completing all steps:

1. ✅ 6 secrets visible in GitHub
2. ✅ GitHub Actions enabled
3. ✅ Workflow runs successfully
4. ✅ Video uploaded to YouTube
5. ✅ Automation runs 3x daily

---

## 🎊 YOU'RE DONE!

Once setup is complete:
- Videos post automatically at 9 AM, 3 PM, 9 PM IST
- ~90 videos per month
- 100% original, monetizable content
- Zero server costs
- Fully automated

---

## 🆘 NEED HELP?

**Check these files:**
- `OAUTH_COMPLETE_SETUP.md` - Detailed OAuth guide
- `GITHUB_SECRETS_SETUP.md` - Secrets setup
- `FINAL_DEPLOYMENT_CHECKLIST.md` - Complete checklist

**Or review GitHub Actions logs for errors**

---

## 🚀 CURRENT STEP

**You are here:** Step 1 - GitHub CLI Authentication

**Terminal 4 is waiting for you to:**
1. Open https://github.com/login/device
2. Enter the code shown
3. Authorize GitHub CLI

**Once authenticated, proceed to Step 2!**