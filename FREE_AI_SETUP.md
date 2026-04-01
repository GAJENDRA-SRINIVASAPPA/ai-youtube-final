# 🆓 100% FREE AI Setup Guide

## 🎯 Goal: Run YouTube Automation with ZERO Monthly Costs!

This guide shows you how to use **completely FREE AI alternatives** instead of OpenAI.

---

## 🚀 Option 1: Ollama (BEST - 100% FREE, Runs Locally)

### What is Ollama?
- **FREE forever** - runs on your computer
- **No API keys needed**
- **No internet required** (after initial download)
- **Fast and private**
- **Best models:** Llama 3.2, Mistral, Gemma

### Setup Steps (5 minutes)

#### 1. Install Ollama
```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# Download from: https://ollama.com/download
```

#### 2. Download a Model
```bash
# Recommended: Llama 3.2 (3B - fast, good quality)
ollama pull llama3.2

# Alternative: Llama 3.2 1B (faster, smaller)
ollama pull llama3.2:1b

# Alternative: Mistral (7B - better quality, slower)
ollama pull mistral
```

#### 3. Test It
```bash
ollama run llama3.2
# Type: "Write a 60-second viral YouTube script about AI"
# Press Ctrl+D to exit
```

#### 4. Configure Your System

Add to `.env` file:
```bash
# Use Ollama (FREE local AI)
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2

# Remove or comment out OpenAI
# OPENAI_API_KEY=
```

#### 5. Start Ollama Server
```bash
# Start Ollama in background
ollama serve

# Or on macOS, it starts automatically
```

### ✅ Done! Your system now uses FREE local AI!

**Cost:** $0/month forever
**Speed:** Very fast (runs on your computer)
**Quality:** Excellent for YouTube Shorts scripts

---

## 🚀 Option 2: Groq (FREE API - Very Fast!)

### What is Groq?
- **FREE API** with generous limits
- **Extremely fast** (faster than OpenAI)
- **No credit card required**
- **Great models:** Llama 3.3 70B, Mixtral

### Setup Steps (3 minutes)

#### 1. Get FREE API Key
1. Go to: https://console.groq.com/
2. Sign up (free, no credit card)
3. Go to API Keys section
4. Create new API key
5. Copy the key

#### 2. Configure Your System

Add to `.env` file:
```bash
# Use Groq (FREE API)
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
GROQ_MODEL=llama-3.3-70b-versatile

# Remove or comment out OpenAI
# OPENAI_API_KEY=
```

#### 3. Add to GitHub Secrets

Go to: https://github.com/GAJENDRA-SRINIVASAPPA/ai-youtube-automation/settings/secrets/actions

Add secret:
```
Name: GROQ_API_KEY
Value: gsk_xxxxxxxxxxxxx
```

### ✅ Done! Your system now uses FREE Groq API!

**Cost:** $0/month (FREE tier)
**Speed:** Extremely fast
**Quality:** Excellent (Llama 3.3 70B)
**Limits:** Very generous for YouTube automation

---

## 🚀 Option 3: HuggingFace (FREE API)

### What is HuggingFace?
- **FREE API** for inference
- **Many models available**
- **No credit card required**

### Setup Steps (3 minutes)

#### 1. Get FREE API Key
1. Go to: https://huggingface.co/
2. Sign up (free)
3. Go to Settings → Access Tokens
4. Create new token (read access)
5. Copy the token

#### 2. Configure Your System

Add to `.env` file:
```bash
# Use HuggingFace (FREE API)
HUGGINGFACE_API_KEY=hf_xxxxxxxxxxxxx
HUGGINGFACE_MODEL=meta-llama/Llama-3.2-3B-Instruct

# Remove or comment out OpenAI
# OPENAI_API_KEY=
```

#### 3. Add to GitHub Secrets

Add secret:
```
Name: HUGGINGFACE_API_KEY
Value: hf_xxxxxxxxxxxxx
```

### ✅ Done! Your system now uses FREE HuggingFace API!

**Cost:** $0/month (FREE tier)
**Speed:** Good
**Quality:** Good
**Limits:** Sufficient for YouTube automation

---

## 📊 Comparison: FREE vs Paid

| Provider | Cost | Speed | Quality | Setup | Best For |
|----------|------|-------|---------|-------|----------|
| **Ollama** | FREE | ⚡⚡⚡ Very Fast | ⭐⭐⭐⭐ Excellent | Easy | Local use, privacy |
| **Groq** | FREE | ⚡⚡⚡⚡ Fastest | ⭐⭐⭐⭐⭐ Best | Very Easy | Cloud automation |
| **HuggingFace** | FREE | ⚡⚡ Good | ⭐⭐⭐ Good | Easy | Alternative option |
| OpenAI | $0.13/mo | ⚡⚡⚡ Fast | ⭐⭐⭐⭐⭐ Best | Very Easy | If you want to pay |

---

## 🎯 Recommended Setup

### For Local Testing (Your Computer)
**Use Ollama** - It's FREE, fast, and works offline!

```bash
# Install Ollama
brew install ollama  # macOS
# or download from ollama.com

# Download model
ollama pull llama3.2

# Configure
echo "OLLAMA_URL=http://localhost:11434" >> .env
echo "OLLAMA_MODEL=llama3.2" >> .env
```

### For GitHub Actions (Cloud Automation)
**Use Groq** - It's FREE, very fast, and works great in cloud!

```bash
# Get FREE API key from console.groq.com
# Add to GitHub Secrets:
# GROQ_API_KEY=gsk_xxxxx
```

---

## 🔧 How the System Chooses AI Provider

The system automatically tries providers in this order:

1. **Ollama** (if running locally)
2. **Groq** (if API key provided)
3. **OpenAI** (if API key provided)
4. **HuggingFace** (if API key provided)
5. **Template fallback** (always works, no AI)

You don't need to change any code - just set the environment variables!

---

## 💡 Pro Tips

### Tip 1: Use Ollama Locally, Groq in Cloud
```bash
# Local .env file (for testing)
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2

# GitHub Secrets (for automation)
GROQ_API_KEY=gsk_xxxxx
GROQ_MODEL=llama-3.3-70b-versatile
```

### Tip 2: Best Models for YouTube Shorts

**Ollama (Local):**
- `llama3.2` - Best balance (3B parameters)
- `llama3.2:1b` - Fastest (1B parameters)
- `mistral` - Best quality (7B parameters)

**Groq (Cloud):**
- `llama-3.3-70b-versatile` - Best overall
- `mixtral-8x7b-32768` - Good alternative

### Tip 3: Speed Up Ollama
```bash
# Use smaller model for faster generation
ollama pull llama3.2:1b

# Or use GPU acceleration (if you have NVIDIA GPU)
# Ollama automatically uses GPU if available
```

---

## ✅ Verification

### Test Ollama
```bash
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2",
  "prompt": "Write a 60-second viral YouTube script about AI",
  "stream": false
}'
```

### Test Groq
```bash
curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "llama-3.3-70b-versatile",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

---

## 🎬 Final Setup

### Update Your .env File

**For 100% FREE setup:**
```bash
# FREE AI (choose one)
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
# OR
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
GROQ_MODEL=llama-3.3-70b-versatile

# Other required keys (all FREE)
PEXELS_API_KEY=0r7S7j0f4yYq2LSuaMop3Bf4DdqBo0Ek0A7P1vLwe4s4NjZCpfm6XoXt
YOUTUBE_CHANNEL_ID=UC76iyowuIr134_o-kJJPd6g
NEWS_API_KEY=22ba50e789d44e698425f97361c8e924
OAUTH_CREDENTIALS={"installed":{...}}
```

### Update GitHub Secrets

**For cloud automation (Groq recommended):**
```
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
PEXELS_API_KEY=0r7S7j0f4yYq2LSuaMop3Bf4DdqBo0Ek0A7P1vLwe4s4NjZCpfm6XoXt
YOUTUBE_CHANNEL_ID=UC76iyowuIr134_o-kJJPd6g
NEWS_API_KEY=22ba50e789d44e698425f97361c8e924
OAUTH_CREDENTIALS={"installed":{...}}
```

---

## 🎉 Result

**Monthly Cost: $0.00** (100% FREE!)

Your YouTube automation system now runs completely FREE using:
- ✅ Ollama or Groq for AI scripts (FREE)
- ✅ Pexels for stock footage (FREE)
- ✅ gTTS for voice narration (FREE)
- ✅ YouTube API (FREE)
- ✅ NewsAPI (FREE)
- ✅ GitHub Actions (FREE)

**Total: $0/month for unlimited videos!** 🎊

---

## 🆘 Troubleshooting

### Ollama not connecting?
```bash
# Check if Ollama is running
ollama list

# Start Ollama server
ollama serve

# Test connection
curl http://localhost:11434/api/tags
```

### Groq API not working?
- Check API key is correct
- Verify you're using the right model name
- Check Groq console for usage limits

### Want to switch providers?
Just change the environment variables - the system automatically detects and uses the available provider!

---

## 📚 More Resources

- **Ollama:** https://ollama.com/
- **Groq:** https://console.groq.com/
- **HuggingFace:** https://huggingface.co/
- **Model Comparison:** https://artificialanalysis.ai/

---

**You're now set up for 100% FREE YouTube automation!** 🚀🎬