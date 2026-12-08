    CREATE TABLE IF NOT EXISTS Campaigns (
        CampaignID INTEGER PRIMARY KEY AUTOINCREMENT,
        CampaignName TEXT NOT NULL CHECK (length(CampaignName) <= 100),
        DungeonMaster TEXT NOT NULL CHECK (length(DungeonMaster) <= 100),
        Description TEXT CHECK (length(Description) <= 500),
        StartDate TEXT NOT NULL,
        Status TEXT NOT NULL DEFAULT 'Planned',
        CHECK (Status IN ('Planned','Active','Completed'))
    );
    CREATE TABLE IF NOT EXISTS Players (
        PlayerID INTEGER PRIMARY KEY AUTOINCREMENT,
        FirstName TEXT NOT NULL CHECK (length(FirstName) <= 50),
        LastName TEXT NOT NULL CHECK (length(LastName) <= 50),
        Email TEXT COLLATE NOCASE NOT NULL UNIQUE CHECK (length(Email) <= 100)
    );
    CREATE TABLE IF NOT EXISTS Characters (
        CharacterID INTEGER PRIMARY KEY AUTOINCREMENT,
        PlayerID INTEGER NOT NULL REFERENCES Players(PlayerID),
        CampaignID INTEGER NOT NULL REFERENCES Campaigns(CampaignID),
        CharacterName TEXT NOT NULL CHECK (length(CharacterName) <= 100),
        Race TEXT NOT NULL CHECK (length(Race) <= 50),
        CharacterClass TEXT NOT NULL CHECK (length(CharacterClass) <= 50),
        CharacterLevel INTEGER NOT NULL DEFAULT 1,
        MaxHitPoints INTEGER NOT NULL,
        CurrentHitPoints INTEGER NOT NULL,
        CHECK (CharacterLevel BETWEEN 1 AND 20),
        CHECK (MaxHitPoints > 0),
        CHECK (CurrentHitPoints BETWEEN 0 AND MaxHitPoints),
        CHECK (length(TRIM(CharacterName)) > 0)
    );
    CREATE TABLE IF NOT EXISTS Sessions (
        SessionID INTEGER PRIMARY KEY AUTOINCREMENT,
        CampaignID INTEGER NOT NULL REFERENCES Campaigns(CampaignID),
        SessionTitle TEXT NOT NULL CHECK (length(SessionTitle) <= 100),
        SessionDate TEXT NOT NULL,
        SessionNotes TEXT
    );

