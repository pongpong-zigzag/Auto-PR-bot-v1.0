"""Modern GUI for Auto PR Bot using tkinter."""

import threading
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from typing import Optional

from .bot import AutoPRBot
from .config import Config


class TextLogger:
    """Logger that writes to a tkinter Text widget."""
    
    def __init__(self, text_widget: tk.Text):
        self.text_widget = text_widget
        self.colors = {
            "✅": "#28a745",  # green
            "❌": "#dc3545",  # red
            "⚠️": "#ffc107",  # yellow
            "ℹ️": "#17a2b8",  # blue
            "🤖": "#6f42c1",  # purple
            "🔀": "#fd7e14",  # orange
            "📋": "#20c997",  # teal
            "📝": "#0dcaf0",  # cyan
            "⏱️": "#6c757d",  # gray
            "🔄": "#0d6efd",  # blue
        }

    def __call__(self, message: str) -> None:
        """Log a message to the text widget."""
        self.text_widget.after(0, self._append, message)

    def _append(self, message: str) -> None:
        """Append message to text widget with appropriate styling."""
        # Check for emoji at start of message for coloring
        color = "#212529"  # default dark color
        for emoji, emoji_color in self.colors.items():
            if emoji in message:
                color = emoji_color
                break
        
        # Insert message
        start_pos = self.text_widget.index("end-1c")
        self.text_widget.insert(tk.END, message + "\n")
        end_pos = self.text_widget.index("end-1c")
        
        # Apply color tag
        tag_name = f"color_{color.replace('#', '')}"
        self.text_widget.tag_config(tag_name, foreground=color)
        self.text_widget.tag_add(tag_name, start_pos, end_pos)
        
        # Scroll to end
        self.text_widget.see(tk.END)


class ModernButton(tk.Canvas):
    """A modern, styled button widget."""
    
    def __init__(self, parent, text: str, command, bg_color: str = "#0d6efd", 
                 fg_color: str = "white", hover_color: str = "#0b5ed7", **kwargs):
        super().__init__(parent, height=40, highlightthickness=0, **kwargs)
        
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.fg_color = fg_color
        self.command = command
        self.text = text
        
        self.rect = self.create_rectangle(0, 0, 0, 0, fill=bg_color, outline="")
        self.text_id = self.create_text(0, 0, text=text, fill=fg_color, 
                                        font=("Segoe UI", 10, "bold"))
        
        self.bind("<Configure>", self._on_resize)
        self.bind("<Button-1>", self._on_click)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        
    def _on_resize(self, event):
        """Handle resize event."""
        width, height = event.width, event.height
        self.coords(self.rect, 0, 0, width, height)
        self.coords(self.text_id, width // 2, height // 2)
        
    def _on_click(self, event):
        """Handle click event."""
        if self.command:
            self.command()
            
    def _on_enter(self, event):
        """Handle mouse enter event."""
        self.itemconfig(self.rect, fill=self.hover_color)
        
    def _on_leave(self, event):
        """Handle mouse leave event."""
        self.itemconfig(self.rect, fill=self.bg_color)


class StatusBar(tk.Frame):
    """Modern status bar widget."""
    
    def __init__(self, parent):
        super().__init__(parent, bg="#f8f9fa", height=30)
        self.pack_propagate(False)
        
        self.label = tk.Label(self, text="Ready", bg="#f8f9fa", 
                             fg="#6c757d", font=("Segoe UI", 9))
        self.label.pack(side=tk.LEFT, padx=10, pady=5)
        
    def set_status(self, text: str, color: str = "#6c757d"):
        """Set the status text and color."""
        self.label.config(text=text, fg=color)


class AutoPRBotApp(tk.Tk):
    """Modern GUI application for Auto PR Bot."""
    
    def __init__(self):
        super().__init__()
        
        self.title("Auto PR Bot v1.0 - GitHub Automation")
        self.geometry("900x750")
        self.configure(bg="#ffffff")
        
        # Make window resizable with minimum size
        self.minsize(800, 650)
        
        # Variables
        self.config = Config()
        self._bg_thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()
        
        # Build UI
        self._build_ui()
        
        # Set window icon (if available)
        try:
            self.iconbitmap("icon.ico")
        except:
            pass
    
    def _build_ui(self):
        """Build the user interface."""
        # Header
        header = tk.Frame(self, bg="#0d6efd", height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title_label = tk.Label(
            header,
            text="🤖 Auto PR Bot",
            bg="#0d6efd",
            fg="white",
            font=("Segoe UI", 24, "bold")
        )
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(
            header,
            text="Automated GitHub Pull Request Management",
            bg="#0d6efd",
            fg="#b6d4fe",
            font=("Segoe UI", 11)
        )
        subtitle_label.pack()
        
        # Main content area
        content = tk.Frame(self, bg="#ffffff")
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Configuration Section
        config_frame = tk.LabelFrame(
            content,
            text="  Configuration  ",
            bg="#ffffff",
            fg="#212529",
            font=("Segoe UI", 12, "bold"),
            relief=tk.GROOVE,
            borderwidth=2
        )
        config_frame.pack(fill=tk.X, pady=(0, 15))
        
        config_inner = tk.Frame(config_frame, bg="#ffffff")
        config_inner.pack(fill=tk.X, padx=15, pady=15)
        
        # Input fields
        fields = [
            ("🔑 GitHub Token", "github_token", True),
            ("👤 Repository Owner", "repo_owner", False),
            ("📦 Repository Name", "repo_name", False),
            ("🌿 Base Branch", "base_branch", False),
            ("🔀 Head Branch", "head_branch", False),
            ("⏱️ Interval (seconds)", "interval_seconds", False),
        ]
        
        self.entries = {}
        
        for idx, (label_text, attr_name, is_password) in enumerate(fields):
            # Label
            label = tk.Label(
                config_inner,
                text=label_text,
                bg="#ffffff",
                fg="#495057",
                font=("Segoe UI", 10),
                anchor="w"
            )
            label.grid(row=idx, column=0, sticky="w", pady=8, padx=(0, 15))
            
            # Entry
            entry = tk.Entry(
                config_inner,
                font=("Segoe UI", 10),
                relief=tk.SOLID,
                borderwidth=1,
                show="•" if is_password else ""
            )
            entry.grid(row=idx, column=1, sticky="ew", pady=8)
            
            # Set default values
            default_value = getattr(self.config, attr_name)
            if default_value:
                entry.insert(0, str(default_value))
            
            self.entries[attr_name] = entry
            
            # Bind entry events for styling
            entry.bind("<FocusIn>", lambda e: e.widget.config(borderwidth=2))
            entry.bind("<FocusOut>", lambda e: e.widget.config(borderwidth=1))
        
        config_inner.columnconfigure(1, weight=1)
        
        # Buttons Section
        buttons_frame = tk.Frame(content, bg="#ffffff")
        buttons_frame.pack(fill=tk.X, pady=(0, 15))
        
        button_configs = [
            ("▶️ Run Once", self.on_run_once, "#28a745", "#218838", 140),
            ("🔄 Start Loop", self.on_start_loop, "#0d6efd", "#0b5ed7", 140),
            ("⏹️ Stop Loop", self.on_stop_loop, "#dc3545", "#c82333", 140),
            ("🗑️ Clear Logs", self.on_clear_logs, "#6c757d", "#5a6268", 140),
        ]
        
        for idx, (text, command, bg, hover, width) in enumerate(button_configs):
            btn = ModernButton(
                buttons_frame,
                text=text,
                command=command,
                bg_color=bg,
                hover_color=hover,
                width=width
            )
            btn.pack(side=tk.LEFT, padx=5)
        
        # Logs Section
        logs_frame = tk.LabelFrame(
            content,
            text="  Activity Logs  ",
            bg="#ffffff",
            fg="#212529",
            font=("Segoe UI", 12, "bold"),
            relief=tk.GROOVE,
            borderwidth=2
        )
        logs_frame.pack(fill=tk.BOTH, expand=True)
        
        logs_inner = tk.Frame(logs_frame, bg="#ffffff")
        logs_inner.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Log text widget with scrollbar
        self.log_text = tk.Text(
            logs_inner,
            font=("Consolas", 9),
            bg="#f8f9fa",
            fg="#212529",
            relief=tk.FLAT,
            wrap=tk.WORD,
            borderwidth=0,
            padx=10,
            pady=10
        )
        
        scrollbar = ttk.Scrollbar(logs_inner, command=self.log_text.yview)
        self.log_text.config(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Welcome message
        self.log_text.insert(tk.END, "Welcome to Auto PR Bot! 🚀\n")
        self.log_text.insert(tk.END, "="*80 + "\n\n")
        self.log_text.insert(tk.END, "Please configure your GitHub repository details above and click\n")
        self.log_text.insert(tk.END, "'Run Once' for a single execution or 'Start Loop' for continuous operation.\n\n")
        self.log_text.insert(tk.END, "="*80 + "\n")
        
        # Status Bar
        self.status_bar = StatusBar(self)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def _update_config_from_entries(self) -> None:
        """Update configuration from entry fields."""
        self.config.github_token = self.entries["github_token"].get().strip()
        self.config.repo_owner = self.entries["repo_owner"].get().strip()
        self.config.repo_name = self.entries["repo_name"].get().strip()
        self.config.base_branch = self.entries["base_branch"].get().strip() or "main"
        self.config.head_branch = self.entries["head_branch"].get().strip() or "dev"
        
        try:
            self.config.interval_seconds = int(self.entries["interval_seconds"].get().strip() or "60")
        except ValueError:
            self.config.interval_seconds = 60
    
    def _create_bot(self) -> Optional[AutoPRBot]:
        """Create and validate bot instance."""
        self._update_config_from_entries()
        
        is_valid, error_msg = self.config.validate()
        if not is_valid:
            messagebox.showerror("Configuration Error", error_msg)
            self.status_bar.set_status(f"Error: {error_msg}", "#dc3545")
            return None
        
        logger = TextLogger(self.log_text)
        bot = AutoPRBot(
            token=self.config.github_token,
            repo=self.config.repo_fullname,
            base_branch=self.config.base_branch,
            head_branch=self.config.head_branch,
            logger=logger
        )
        
        return bot
    
    def on_run_once(self):
        """Handle 'Run Once' button click."""
        bot = self._create_bot()
        if not bot:
            return
        
        self.status_bar.set_status("Running single cycle...", "#0d6efd")
        threading.Thread(target=self._run_once_thread, args=(bot,), daemon=True).start()
    
    def _run_once_thread(self, bot: AutoPRBot):
        """Run bot once in background thread."""
        try:
            bot.run_once()
            self.status_bar.set_status("Cycle completed successfully ✅", "#28a745")
        except Exception as e:
            bot.log(f"❌ Error: {e}")
            self.status_bar.set_status(f"Error: {e}", "#dc3545")
    
    def on_start_loop(self):
        """Handle 'Start Loop' button click."""
        if self._bg_thread and self._bg_thread.is_alive():
            messagebox.showinfo("Already Running", "The bot loop is already running.")
            return
        
        bot = self._create_bot()
        if not bot:
            return
        
        self._stop_event.clear()
        self._bg_thread = threading.Thread(
            target=self._loop_worker,
            args=(bot, self.config.interval_seconds),
            daemon=True
        )
        self._bg_thread.start()
        
        self.status_bar.set_status(
            f"Loop running (interval: {self.config.interval_seconds}s) 🔄",
            "#0d6efd"
        )
    
    def _loop_worker(self, bot: AutoPRBot, interval: int):
        """Background worker for continuous loop."""
        while not self._stop_event.is_set():
            try:
                bot.run_once()
            except Exception as e:
                bot.log(f"❌ Error: {e}")
            
            self._stop_event.wait(interval)
        
        bot.log("🛑 Loop stopped by user")
        self.status_bar.set_status("Loop stopped", "#6c757d")
    
    def on_stop_loop(self):
        """Handle 'Stop Loop' button click."""
        if not self._bg_thread or not self._bg_thread.is_alive():
            messagebox.showinfo("Not Running", "No loop is currently running.")
            return
        
        self._stop_event.set()
        self.log_text.insert(tk.END, "\n🛑 Stopping loop...\n")
        self.log_text.see(tk.END)
        self.status_bar.set_status("Stopping loop...", "#ffc107")
    
    def on_clear_logs(self):
        """Handle 'Clear Logs' button click."""
        self.log_text.delete(1.0, tk.END)
        self.log_text.insert(tk.END, "Logs cleared.\n\n")
        self.status_bar.set_status("Logs cleared", "#6c757d")


def run_app():
    """Run the Auto PR Bot GUI application."""
    app = AutoPRBotApp()
    app.mainloop()


if __name__ == "__main__":
    run_app()

