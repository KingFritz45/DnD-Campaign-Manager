"""Integration tests for the D&D Campaign Manager SQLite repositories.
Run directly or with python -m unittest -v test_crud.
Uses committed temporary records; run against a development database only.
"""
import unittest
from dataclasses import replace
from datetime import date
from uuid import uuid4

import sqlite3
from tempfile import TemporaryDirectory
from pathlib import Path
from database import Database

from models import Campaign, Player, Character, Session
from repository import (
    CampaignRepository, PlayerRepository, CharacterRepository, SessionRepository,
)


class RepositoryTests(unittest.TestCase):
    """Verify CRUD and database constraints using isolated test records."""

    def setUp(self):
        self.tag = uuid4().hex[:12]
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        db = Database(Path(folder.name) / "test.db")
        self.campaigns = CampaignRepository(db)
        self.players = PlayerRepository(db)
        self.characters = CharacterRepository(db)
        self.sessions = SessionRepository(db)

    def create_record(self, repository, kind, record):
        """Insert a record and register cleanup in reverse dependency order."""
        record_id = getattr(repository, f"create_{kind}")(record)
        self.addCleanup(getattr(repository, f"delete_{kind}"), record_id)
        return replace(record, **{f"{kind}_id": record_id})

    def campaign(self):
        return self.create_record(self.campaigns, "campaign", Campaign(
            0, f"TEST {self.tag}", "Test DM", "Temporary test", date.today(), "Planned"
        ))

    def player(self):
        return self.create_record(self.players, "player", Player(
            0, "Test", "Player", f"test-{self.tag}@example.com"
        ))

    def character(self, campaign, player):
        return self.create_record(self.characters, "character", Character(
            0, player.player_id, campaign.campaign_id, f"TEST {self.tag}",
            "Human", "Fighter", 1, 12, 12
        ))

    def verify_crud(self, repository, kind, plural, original, updated):
        """Check read, update, persisted values and deletion after creation."""
        key = f"{kind}_id"
        record_id = getattr(original, key)
        read = getattr(repository, f"get_all_{plural}")
        self.assertIn(original, read())
        self.assertTrue(getattr(repository, f"update_{kind}")(updated))
        self.assertIn(updated, read())
        self.assertTrue(getattr(repository, f"delete_{kind}")(record_id))
        self.assertFalse(any(getattr(row, key) == record_id for row in read()))

    def test_campaign_crud(self):
        record = self.campaign()
        self.verify_crud(self.campaigns, "campaign", "campaigns", record,
                         replace(record, status="Active"))

    def test_player_crud(self):
        record = self.player()
        self.verify_crud(self.players, "player", "players", record,
                         replace(record, last_name="Updated"))

    def test_character_crud(self):
        record = self.character(self.campaign(), self.player())
        self.verify_crud(self.characters, "character", "characters", record,
                         replace(record, character_level=2, max_hit_points=20,
                                 current_hit_points=15))

    def test_session_crud(self):
        campaign = self.campaign()
        record = self.create_record(self.sessions, "session", Session(
            0, campaign.campaign_id, f"TEST {self.tag}", date.today(), "Initial notes"
        ))
        self.verify_crud(self.sessions, "session", "sessions", record,
                         replace(record, session_notes="Updated notes"))

    def test_invalid_character_level(self):
        record = self.character(self.campaign(), self.player())
        with self.assertRaises(sqlite3.IntegrityError):
            self.characters.update_character(replace(record, character_level=21))
        self.assertIn(record, self.characters.get_all_characters())

    def test_invalid_hit_points(self):
        record = self.character(self.campaign(), self.player())
        with self.assertRaises(sqlite3.IntegrityError):
            self.characters.update_character(replace(record, current_hit_points=13))
        self.assertIn(record, self.characters.get_all_characters())

    def test_foreign_key_protection(self):
        campaign = self.campaign()
        self.character(campaign, self.player())
        with self.assertRaises(sqlite3.IntegrityError):
            self.campaigns.delete_campaign(campaign.campaign_id)
        self.assertIn(campaign, self.campaigns.get_all_campaigns())

    def test_dashboard_counts(self):
        expected = {
            "Campaigns": len(self.campaigns.get_all_campaigns()),
            "Players": len(self.players.get_all_players()),
            "Characters": len(self.characters.get_all_characters()),
            "Sessions": len(self.sessions.get_all_sessions()),
        }
        self.assertEqual(expected, self.characters.get_dashboard_stats())


if __name__ == "__main__":
    unittest.main(verbosity=2)
