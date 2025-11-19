"""Configuration management for Auto PR Bot."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Config:
    """Configuration settings for the Auto PR Bot."""
    
    github_token: str = ""
    repo_owner: str = ""
    repo_name: str = ""
    base_branch: str = "main"
    head_branch: str = "dev"
    interval_seconds: int = 60
    
    @property
    def repo_fullname(self) -> str:
        """Return the full repository name in 'owner/repo' format."""
        if self.repo_owner and self.repo_name:
            return f"{self.repo_owner}/{self.repo_name}"
        return ""
    
    def validate(self) -> tuple[bool, Optional[str]]:
        """
        Validate the configuration.
        
        Returns:
            tuple: (is_valid, error_message)
        """
        if not self.github_token:
            return False, "GitHub token is required"
        if not self.repo_owner:
            return False, "Repository owner is required"
        if not self.repo_name:
            return False, "Repository name is required"
        if not self.base_branch:
            return False, "Base branch is required"
        if not self.head_branch:
            return False, "Head branch is required"
        if self.interval_seconds < 1:
            return False, "Interval must be at least 1 second"
        return True, None

