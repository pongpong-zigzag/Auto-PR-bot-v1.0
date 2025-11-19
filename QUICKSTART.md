# 🚀 Quick Start Guide

Get up and running with Auto PR Bot in under 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Get Your GitHub Token

1. Go to [GitHub Settings → Developer Settings → Personal Access Tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Name it "Auto PR Bot"
4. Check the `repo` scope
5. Click "Generate token"
6. **Copy the token** (you won't see it again!)

## Step 3: Launch the Application

```bash
python app.py
```

## Step 4: Configure

Fill in the form:
- **GitHub Token**: Paste your token from Step 2
- **Repository Owner**: Your GitHub username (e.g., `octocat`)
- **Repository Name**: Your repo name (e.g., `hello-world`)
- **Base Branch**: Usually `main` (default)
- **Head Branch**: Usually `dev` (default)
- **Interval**: How often to run in seconds (default: 60)

## Step 5: Run

Choose an option:
- **▶️ Run Once**: Test with a single execution
- **🔄 Start Loop**: Run continuously
- **⏹️ Stop Loop**: Stop the loop when done

## 🎉 That's It!

Watch the activity logs to see your bot in action. The bot will:
1. ✅ Create the `dev` branch if it doesn't exist
2. ✅ Update README.md on the `dev` branch
3. ✅ Create a PR from `dev` → `main`
4. ✅ Auto-merge the PR

## 💡 Tips

- Start with "Run Once" to test your configuration
- Check the activity logs for real-time feedback
- Use "Clear Logs" to clean up the display
- Increase the interval if you hit rate limits

## ⚠️ Common Issues

**Token Error?** 
- Make sure your token has `repo` scope
- Check if the token is copied correctly (no extra spaces)

**404 Error?**
- Verify your username and repository name
- Make sure the repository exists

**Can't Merge?**
- Check if branch protection rules are blocking auto-merge
- Ensure your token has write permissions

## 📚 Need More Help?

Check out the full [README.md](README.md) for detailed documentation!

