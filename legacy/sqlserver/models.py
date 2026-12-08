
"""
D&D Campaign Manager
Data Models Module

Defines the object-oriented data models used throughout
the application. Each class represents a corresponding
table in the SQL Server database.
"""

from dataclasses import dataclass
from datetime import date


# ==================================================
# CAMPAIGN MODEL
# ==================================================

@dataclass
class Campaign:
    """Represents a D&D campaign."""

    campaign_id: int
    campaign_name: str
    dungeon_master: str
    description: str | None
    start_date: date
    status: str

    @property
    def is_active(self) -> bool:
        """Check whether the campaign is active."""
        return self.status == "Active"

    def __str__(self) -> str:
        return self.campaign_name


# ==================================================
# PLAYER MODEL
# ==================================================

@dataclass
class Player:
    """Represents a player participating in campaigns."""

    player_id: int
    first_name: str
    last_name: str
    email: str

    @property
    def full_name(self) -> str:
        """Return the player's full name."""
        return f"{self.first_name} {self.last_name}"

    def __str__(self) -> str:
        return self.full_name


# ==================================================
# CHARACTER MODEL
# ==================================================

@dataclass
class Character:
    """Represents a playable D&D character."""

    character_id: int
    player_id: int
    campaign_id: int
    character_name: str
    race: str
    character_class: str
    character_level: int
    max_hit_points: int
    current_hit_points: int

    @property
    def health_percentage(self) -> float:
        """Calculate the character's remaining health."""

        if self.max_hit_points <= 0:
            return 0.0

        return (
            self.current_hit_points / self.max_hit_points
        ) * 100

    @property
    def health_status(self) -> str:
        """Return the character's current health condition."""

        if self.current_hit_points <= 0:
            return "Unconscious"

        if self.health_percentage <= 25:
            return "Critical"

        if self.health_percentage <= 50:
            return "Injured"

        if self.health_percentage < 100:
            return "Healthy"

        return "Full Health"

    @property
    def character_summary(self) -> str:
        """Return a readable character description."""

        return (
            f"Level {self.character_level} "
            f"{self.race} {self.character_class}"
        )

    def __str__(self) -> str:
        return self.character_name


# ==================================================
# SESSION MODEL
# ==================================================

@dataclass
class Session:
    """Represents a recorded campaign session."""

    session_id: int
    campaign_id: int
    session_title: str
    session_date: date
    session_notes: str | None

    @property
    def has_notes(self) -> bool:
        """Check whether the session contains notes."""
        return bool(
            self.session_notes and self.session_notes.strip()
        )

    @property
    def formatted_date(self) -> str:
        """Return the session date in a readable format."""
        return self.session_date.strftime("%B %d, %Y")

    def __str__(self) -> str:
        return self.session_title
