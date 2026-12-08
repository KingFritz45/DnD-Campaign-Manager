"""D&D Campaign Manager: SQL Server data access and CRUD operations."""

from contextlib import closing
from typing import Any

from database import Database
from models import Campaign, Player, Character, Session


class BaseRepository:
    """Share connection management and parameterized SQL execution."""

    def __init__(self, db: Database | None = None):
        self.db = db if db is not None else Database()

    def _fetch_all(self, sql: str, params: tuple = ()) -> list:
        """Retrieve rows and close database resources."""
        with closing(self.db.connect()) as connection:
            with closing(connection.cursor()) as cursor:
                cursor.execute(sql, params)
                return cursor.fetchall()

    def _write(self, sql: str, params: tuple, *, return_id: bool = False) -> Any:
        """Commit a write or roll it back if an error occurs."""
        with closing(self.db.connect()) as connection:
            try:
                with closing(connection.cursor()) as cursor:
                    cursor.execute(sql, params)
                    result = int(cursor.fetchone()[0]) if return_id else cursor.rowcount > 0
                connection.commit()
                return result
            except Exception:
                connection.rollback()
                raise


class CampaignRepository(BaseRepository):
    """Manage campaign records."""

    def get_all_campaigns(self) -> list[Campaign]:
        rows = self._fetch_all("""
            SELECT CampaignID, CampaignName, DungeonMaster,
                   Description, StartDate, Status
            FROM dbo.Campaigns ORDER BY CampaignName
        """)
        return [Campaign(*row) for row in rows]

    def create_campaign(self, campaign: Campaign) -> int:
        return self._write("""
            INSERT INTO dbo.Campaigns
                (CampaignName, DungeonMaster, Description, StartDate, Status)
            OUTPUT INSERTED.CampaignID
            VALUES (?, ?, ?, ?, ?)
        """, (campaign.campaign_name, campaign.dungeon_master,
              campaign.description, campaign.start_date, campaign.status), return_id=True)

    def update_campaign(self, campaign: Campaign) -> bool:
        return self._write("""
            UPDATE dbo.Campaigns
            SET CampaignName = ?, DungeonMaster = ?, Description = ?,
                StartDate = ?, Status = ?
            WHERE CampaignID = ?
        """, (campaign.campaign_name, campaign.dungeon_master,
              campaign.description, campaign.start_date, campaign.status,
              campaign.campaign_id))

    def delete_campaign(self, campaign_id: int) -> bool:
        """Delete a campaign; SQL Server rejects referenced records."""
        return self._write("DELETE FROM dbo.Campaigns WHERE CampaignID = ?",
                           (campaign_id,))


class PlayerRepository(BaseRepository):
    """Manage player records."""

    def get_all_players(self) -> list[Player]:
        rows = self._fetch_all("""
            SELECT PlayerID, FirstName, LastName, Email
            FROM dbo.Players ORDER BY FirstName, LastName
        """)
        return [Player(*row) for row in rows]

    def create_player(self, player: Player) -> int:
        return self._write("""
            INSERT INTO dbo.Players (FirstName, LastName, Email)
            OUTPUT INSERTED.PlayerID VALUES (?, ?, ?)
        """, (player.first_name, player.last_name, player.email), return_id=True)

    def update_player(self, player: Player) -> bool:
        return self._write("""
            UPDATE dbo.Players SET FirstName = ?, LastName = ?, Email = ?
            WHERE PlayerID = ?
        """, (player.first_name, player.last_name, player.email, player.player_id))

    def delete_player(self, player_id: int) -> bool:
        """Delete a player; SQL Server rejects referenced records."""
        return self._write("DELETE FROM dbo.Players WHERE PlayerID = ?", (player_id,))


class CharacterRepository(BaseRepository):
    """Manage characters and retain existing GUI helper methods."""

    def get_players(self) -> list:
        """Return player IDs and names for existing dropdowns."""
        return self._fetch_all("""
            SELECT PlayerID, FirstName, LastName
            FROM dbo.Players ORDER BY FirstName, LastName
        """)

    def get_campaigns(self) -> list:
        """Return campaign IDs and names for existing dropdowns."""
        return self._fetch_all("""
            SELECT CampaignID, CampaignName
            FROM dbo.Campaigns ORDER BY CampaignName
        """)

    def get_dashboard_stats(self) -> dict[str, int]:
        row = self._fetch_all("""
            SELECT (SELECT COUNT(*) FROM dbo.Campaigns),
                   (SELECT COUNT(*) FROM dbo.Players),
                   (SELECT COUNT(*) FROM dbo.Characters),
                   (SELECT COUNT(*) FROM dbo.Sessions)
        """)[0]
        return dict(zip(("Campaigns", "Players", "Characters", "Sessions"), row))

    def get_all_characters(self) -> list[Character]:
        rows = self._fetch_all("""
            SELECT CharacterID, PlayerID, CampaignID, CharacterName,
                   Race, CharacterClass, CharacterLevel, MaxHitPoints, CurrentHitPoints
            FROM dbo.Characters ORDER BY CharacterID
        """)
        return [Character(*row) for row in rows]

    @staticmethod
    def _character_values(character: Character) -> tuple:
        """Keep insert and update parameters in the same order."""
        return (character.player_id, character.campaign_id, character.character_name,
                character.race, character.character_class, character.character_level,
                character.max_hit_points, character.current_hit_points)

    def create_character(self, character: Character) -> int:
        return self._write("""
            INSERT INTO dbo.Characters
                (PlayerID, CampaignID, CharacterName, Race, CharacterClass,
                 CharacterLevel, MaxHitPoints, CurrentHitPoints)
            OUTPUT INSERTED.CharacterID VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, self._character_values(character), return_id=True)

    def update_character(self, character: Character) -> bool:
        return self._write("""
            UPDATE dbo.Characters
            SET PlayerID = ?, CampaignID = ?, CharacterName = ?, Race = ?,
                CharacterClass = ?, CharacterLevel = ?, MaxHitPoints = ?, CurrentHitPoints = ?
            WHERE CharacterID = ?
        """, (*self._character_values(character), character.character_id))

    def delete_character(self, character_id: int) -> bool:
        return self._write("DELETE FROM dbo.Characters WHERE CharacterID = ?", (character_id,))


class SessionRepository(BaseRepository):
    """Manage campaign session records."""

    def get_all_sessions(self) -> list[Session]:
        rows = self._fetch_all("""
            SELECT SessionID, CampaignID, SessionTitle, SessionDate, SessionNotes
            FROM dbo.Sessions ORDER BY SessionDate DESC, SessionID DESC
        """)
        return [Session(*row) for row in rows]

    def create_session(self, session: Session) -> int:
        return self._write("""
            INSERT INTO dbo.Sessions (CampaignID, SessionTitle, SessionDate, SessionNotes)
            OUTPUT INSERTED.SessionID VALUES (?, ?, ?, ?)
        """, (session.campaign_id, session.session_title, session.session_date,
              session.session_notes), return_id=True)

    def update_session(self, session: Session) -> bool:
        return self._write("""
            UPDATE dbo.Sessions SET CampaignID = ?, SessionTitle = ?,
                SessionDate = ?, SessionNotes = ? WHERE SessionID = ?
        """, (session.campaign_id, session.session_title, session.session_date,
              session.session_notes, session.session_id))

    def delete_session(self, session_id: int) -> bool:
        return self._write("DELETE FROM dbo.Sessions WHERE SessionID = ?", (session_id,))


if __name__ == "__main__":
    # Read-only smoke test: no database records are modified.
    repository = CharacterRepository()
    print("=" * 50)
    print("D&D CAMPAIGN MANAGER | Repository Test")
    print("=" * 50)
    for label, records in (
        ("Campaigns", CampaignRepository().get_all_campaigns()),
        ("Players", PlayerRepository().get_all_players()),
        ("Characters", repository.get_all_characters()),
        ("Sessions", SessionRepository().get_all_sessions()),
    ):
        print(f"\n{label}: {len(records)}")
        for record in records:
            print(f"  - {record}")
    print("\nDashboard:", repository.get_dashboard_stats())
    print("\nRepository read test successful!")
