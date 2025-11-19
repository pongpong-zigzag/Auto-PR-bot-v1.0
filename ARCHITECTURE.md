# 🏗️ Project Architecture

## 📁 Project Structure

```
Auto-PR-bot-v1.0/
│
├── app.py                      # 🚀 Application entry point
│   └─> Launches the GUI application
│
├── src/                        # 📦 Core application package
│   ├── __init__.py            # Package initialization
│   ├── bot.py                 # 🤖 Core bot logic
│   ├── config.py              # ⚙️ Configuration management
│   └── ui.py                  # 🎨 Modern GUI interface
│
├── requirements.txt            # 📋 Python dependencies
├── .gitignore                 # 🚫 Git ignore rules
├── LICENSE                    # 📜 MIT License
├── README.md                  # 📖 Main documentation
├── QUICKSTART.md              # 🚀 Quick start guide
└── ARCHITECTURE.md            # 🏗️ This file

```

## 🔧 Module Breakdown

### `app.py` - Entry Point
```
┌─────────────┐
│   app.py    │  Main entry point
│             │  - Imports run_app() from src.ui
│             │  - Handles errors and keyboard interrupts
└─────────────┘
```

### `src/bot.py` - Core Bot Logic
```
┌──────────────────────────────────────┐
│          AutoPRBot Class             │
├──────────────────────────────────────┤
│ Methods:                             │
│  • __init__()          Initialize    │
│  • generate_random_sentence()        │
│  • branches_have_diffs()             │
│  • ensure_branch_exists()            │
│  • update_readme_on_branch()         │
│  • create_pull_request()             │
│  • merge_pull_request()              │
│  • get_open_pr()                     │
│  • run_once()          Main workflow │
│  • run_loop()          Continuous    │
└──────────────────────────────────────┘
```

### `src/config.py` - Configuration
```
┌──────────────────────────────────────┐
│           Config Class               │
├──────────────────────────────────────┤
│ Properties:                          │
│  • github_token                      │
│  • repo_owner                        │
│  • repo_name                         │
│  • base_branch                       │
│  • head_branch                       │
│  • interval_seconds                  │
│                                      │
│ Methods:                             │
│  • repo_fullname()     Property      │
│  • validate()          Validation    │
└──────────────────────────────────────┘
```

### `src/ui.py` - GUI Interface
```
┌──────────────────────────────────────┐
│       AutoPRBotApp Class             │
├──────────────────────────────────────┤
│ Components:                          │
│  • Header (title, subtitle)          │
│  • Configuration Form                │
│  • Action Buttons                    │
│  • Activity Logs (color-coded)       │
│  • Status Bar                        │
│                                      │
│ Features:                            │
│  • TextLogger (color-coded output)   │
│  • ModernButton (styled buttons)     │
│  • StatusBar (bottom status)         │
│  • Threading (background tasks)      │
└──────────────────────────────────────┘
```

## 🔄 Application Flow

```
┌─────────────┐
│   app.py    │
│  (Entry)    │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│   src/ui.py     │
│ (GUI Creation)  │
└──────┬──────────┘
       │
       ▼
┌─────────────────────────────────────┐
│   User Configures Settings          │
│   (Token, Repo, Branches, etc.)     │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│   User Clicks "Run Once" or         │
│   "Start Loop"                      │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│   src/config.py                     │
│   Validates Configuration           │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│   src/bot.py                        │
│   Creates AutoPRBot Instance        │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│   Bot Workflow:                     │
│   1. Ensure branch exists           │
│   2. Update README on branch        │
│   3. Check for existing PR          │
│   4. Create PR if needed            │
│   5. Merge PR                       │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│   Logs displayed in UI              │
│   Status bar updated                │
└─────────────────────────────────────┘
```

## 🎨 UI Architecture

```
┌────────────────────────────────────────────────┐
│              Window (900x750)                  │
├────────────────────────────────────────────────┤
│  ┌──────────────────────────────────────────┐ │
│  │         Header (Blue Banner)             │ │
│  │   🤖 Auto PR Bot                         │ │
│  │   Automated GitHub PR Management         │ │
│  └──────────────────────────────────────────┘ │
│                                                │
│  ┌──────────────────────────────────────────┐ │
│  │    Configuration Section                 │ │
│  │  ┌────────────────────────────────────┐  │ │
│  │  │ 🔑 GitHub Token:    [••••••••••••] │  │ │
│  │  │ 👤 Repo Owner:      [         ]    │  │ │
│  │  │ 📦 Repo Name:       [         ]    │  │ │
│  │  │ 🌿 Base Branch:     [  main   ]    │  │ │
│  │  │ 🔀 Head Branch:     [   dev   ]    │  │ │
│  │  │ ⏱️ Interval (sec):  [   60    ]    │  │ │
│  │  └────────────────────────────────────┘  │ │
│  └──────────────────────────────────────────┘ │
│                                                │
│  ┌──────────────────────────────────────────┐ │
│  │  [▶️ Run Once] [🔄 Start] [⏹️ Stop]      │ │
│  │                           [🗑️ Clear]     │ │
│  └──────────────────────────────────────────┘ │
│                                                │
│  ┌──────────────────────────────────────────┐ │
│  │         Activity Logs                    │ │
│  │  ┌────────────────────────────────────┐  │ │
│  │  │                                    │  │ │
│  │  │  ✅ Success messages (green)       │  │ │
│  │  │  ❌ Error messages (red)           │  │ │
│  │  │  ⚠️ Warning messages (yellow)      │  │ │
│  │  │  ℹ️ Info messages (blue)           │  │ │
│  │  │                                    │  │ │
│  │  │                                    │  │ │
│  │  └────────────────────────────────────┘  │ │
│  └──────────────────────────────────────────┘ │
│                                                │
│  ┌──────────────────────────────────────────┐ │
│  │  Status: Ready                           │ │
│  └──────────────────────────────────────────┘ │
└────────────────────────────────────────────────┘
```

## 🔌 GitHub API Integration

```
┌──────────────────┐
│   AutoPRBot      │
└────────┬─────────┘
         │
         ▼
┌─────────────────────────────────────┐
│      GitHub REST API v3             │
├─────────────────────────────────────┤
│ Endpoints Used:                     │
│  • GET /repos/{owner}/{repo}/       │
│       compare/{base}...{head}       │
│  • GET /repos/{owner}/{repo}/       │
│       git/ref/heads/{branch}        │
│  • POST /repos/{owner}/{repo}/      │
│       git/refs                      │
│  • GET /repos/{owner}/{repo}/       │
│       contents/{path}               │
│  • PUT /repos/{owner}/{repo}/       │
│       contents/{path}               │
│  • POST /repos/{owner}/{repo}/      │
│       pulls                         │
│  • GET /repos/{owner}/{repo}/       │
│       pulls                         │
│  • PUT /repos/{owner}/{repo}/       │
│       pulls/{number}/merge          │
└─────────────────────────────────────┘
```

## 🧵 Threading Model

```
┌─────────────────────┐
│    Main Thread      │
│   (GUI/Tkinter)     │
└──────────┬──────────┘
           │
           ├─► Background Thread 1
           │   (Run Once)
           │   └─► AutoPRBot.run_once()
           │
           └─► Background Thread 2
               (Loop Worker)
               └─► While not stopped:
                   ├─► AutoPRBot.run_once()
                   └─► time.sleep(interval)
```

## 🎨 Color Scheme

| Element | Color | Hex Code |
|---------|-------|----------|
| Primary (Blue) | Blue | #0d6efd |
| Success (Green) | Green | #28a745 |
| Danger (Red) | Red | #dc3545 |
| Warning (Yellow) | Yellow | #ffc107 |
| Info (Blue) | Cyan | #17a2b8 |
| Secondary (Gray) | Gray | #6c757d |
| Background | White | #ffffff |
| Light Background | Light Gray | #f8f9fa |

## 📊 Data Flow

```
User Input → Config → Validation → Bot → GitHub API → Response → Logs → UI
     ↑                                                                  │
     └──────────────────── Status Updates ───────────────────────────┘
```

## 🔒 Security Considerations

1. **Token Handling**: Password-masked input field
2. **No Persistence**: Tokens are not saved to disk
3. **In-Memory Only**: Configuration stored in memory
4. **Git Ignore**: .gitignore prevents accidental token commits
5. **Least Privilege**: Requires only `repo` scope

## 🚀 Performance

- **Async Operations**: Background threads prevent UI blocking
- **Rate Limiting**: Configurable intervals to respect GitHub limits
- **Efficient API Usage**: Minimal API calls per cycle
- **Memory Efficient**: No caching, direct API calls

## 🔄 Extensibility

The modular design allows easy extension:

- Add new bot features in `src/bot.py`
- Customize UI in `src/ui.py`
- Add configuration options in `src/config.py`
- Support multiple repositories
- Add webhook support
- Implement notification systems

---

**Last Updated**: 2025-11-19

