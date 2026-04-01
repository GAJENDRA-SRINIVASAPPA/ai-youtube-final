# 🔧 Fix OAuth Error 403: access_denied

## ⚠️ The Problem

You're seeing: **"Access blocked: Automation has not completed the Google verification process"**

This happens because the OAuth app is in "Testing" mode and you're not added as a test user.

---

## ✅ Solution: Add Yourself as Test User

### Step 1: Go to Google Cloud Console
Visit: https://console.cloud.google.com/apis/credentials/consent

### Step 2: Click "OAuth consent screen" (left sidebar)

### Step 3: Scroll to "Test users" section

### Step 4: Click "+ ADD USERS"

### Step 5: Add Your Email
Enter: **g9741036727@gmail.com** (your YouTube account email)

Click "SAVE"

### Step 6: Try OAuth Again
```bash
cd /Users/gajendra/Documents/GitHub/Automate-Youtube
source venv/bin/activate
python oauth_only.py
```

Now it should work!

---

## 🎯 Alternative: Publish the App (Optional)

If you want to skip the test user step:

### Step 1: Go to OAuth consent screen
https://console.cloud.google.com/apis/credentials/consent

### Step 2: Click "PUBLISH APP"

### Step 3: Confirm

Now anyone can use it (but you're the only one with the credentials).

---

## 📋 Complete OAuth Setup Checklist

### In Google Cloud Console:
1. ✅ OAuth credentials created (you have client_secrets.json)
2. ⏳ Add test user: g9741036727@gmail.com
3. ⏳ Or publish the app

### In Your Terminal:
1. ⏳ Run: `python oauth_only.py`
2. ⏳ Sign in when browser opens
3. ⏳ Click "Allow"
4. ⏳ token.pickle created

### In GitHub:
1. ⏳ Run: `./add_all_secrets.sh`
2. ⏳ Enable GitHub Actions

---

## 🔍 Verify Your Setup

### Check OAuth Consent Screen:
1. Go to: https://console.cloud.google.com/apis/credentials/consent
2. Should see:
   - App name: "Automation" (or similar)
   - User type: External
   - Publishing status: Testing
   - Test users: g9741036727@gmail.com ✅

### Check Credentials:
1. Go to: https://console.cloud.google.com/apis/credentials
2. Should see:
   - OAuth 2.0 Client ID created
   - Type: Desktop app (or Web application)

---

## 🎯 After Adding Test User

### Run OAuth Again:
```bash
python oauth_only.py
```

### What Should Happen:
1. Browser opens
2. Sign in with g9741036727@gmail.com
3. See permission screen (no error)
4. Click "Allow"
5. Browser shows: "The authentication flow has completed"
6. Terminal shows: "✅ Authentication successful!"
7. File created: token.pickle

---

## 🚀 Then Complete Setup

### Step 1: Add GitHub Secrets
```bash
./add_all_secrets.sh
```

### Step 2: Enable GitHub Actions
Visit: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/settings/actions

Click: "Allow all actions and reusable workflows"

### Step 3: Done!
System runs automatically 3x daily forever.

---

## 💡 Why This Happens

Google requires OAuth apps to either:
1. **Be published** (verified by Google - takes time)
2. **Have test users added** (instant, works immediately)

Since your app is in "Testing" mode, you need to add yourself as a test user.

---

## 📞 Quick Fix Steps

1. **Go to:** https://console.cloud.google.com/apis/credentials/consent
2. **Scroll to:** "Test users" section
3. **Click:** "+ ADD USERS"
4. **Enter:** g9741036727@gmail.com
5. **Click:** "SAVE"
6. **Run:** `python oauth_only.py`
7. **Sign in** and click "Allow"
8. **Done!** ✅

---

## ✅ After This Fix

Once OAuth completes:
- token.pickle file created
- Run: `./add_all_secrets.sh`
- Enable GitHub Actions
- System runs automatically forever

---

**The OAuth app just needs you added as a test user. This takes 30 seconds in Google Cloud Console.**

**Console URL:** https://console.cloud.google.com/apis/credentials/consent