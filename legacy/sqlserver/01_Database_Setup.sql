-- D&D Campaign Manager | SQL Server
-- Run as a complete script on a server where DnDCampaignDB does not exist.
-- Existing databases are not overwritten.
USE master;
GO
IF DB_ID(N'DnDCampaignDB') IS NULL
    CREATE DATABASE DnDCampaignDB;
GO
USE DnDCampaignDB;
GO
SET XACT_ABORT ON;
BEGIN TRY
    BEGIN TRANSACTION;
    IF EXISTS (SELECT 1 FROM sys.tables WHERE schema_id = SCHEMA_ID('dbo') AND name IN ('Campaigns','Players','Characters','Sessions'))
        THROW 50001, 'Project tables already exist. Setup cancelled to preserve existing data.', 1;

    CREATE TABLE dbo.Campaigns (
        CampaignID INT IDENTITY(1,1) PRIMARY KEY,
        CampaignName VARCHAR(100) NOT NULL,
        DungeonMaster VARCHAR(100) NOT NULL,
        Description VARCHAR(500),
        StartDate DATE NOT NULL,
        Status VARCHAR(20) NOT NULL DEFAULT 'Planned',
        CHECK (Status IN ('Planned','Active','Completed'))
    );
    CREATE TABLE dbo.Players (
        PlayerID INT IDENTITY(1,1) PRIMARY KEY,
        FirstName VARCHAR(50) NOT NULL,
        LastName VARCHAR(50) NOT NULL,
        Email VARCHAR(100) NOT NULL UNIQUE
    );
    CREATE TABLE dbo.Characters (
        CharacterID INT IDENTITY(1,1) PRIMARY KEY,
        PlayerID INT NOT NULL REFERENCES dbo.Players(PlayerID),
        CampaignID INT NOT NULL REFERENCES dbo.Campaigns(CampaignID),
        CharacterName VARCHAR(100) NOT NULL,
        Race VARCHAR(50) NOT NULL,
        CharacterClass VARCHAR(50) NOT NULL,
        CharacterLevel INT NOT NULL DEFAULT 1,
        MaxHitPoints INT NOT NULL,
        CurrentHitPoints INT NOT NULL,
        CHECK (CharacterLevel BETWEEN 1 AND 20),
        CHECK (MaxHitPoints > 0),
        CHECK (CurrentHitPoints BETWEEN 0 AND MaxHitPoints),
        CHECK (LEN(TRIM(CharacterName)) > 0)
    );
    CREATE TABLE dbo.Sessions (
        SessionID INT IDENTITY(1,1) PRIMARY KEY,
        CampaignID INT NOT NULL REFERENCES dbo.Campaigns(CampaignID),
        SessionTitle VARCHAR(100) NOT NULL,
        SessionDate DATE NOT NULL,
        SessionNotes VARCHAR(MAX)
    );

    -- Insert parent records before dependent records.
    INSERT INTO dbo.Campaigns (CampaignName,DungeonMaster,Description,StartDate,Status) VALUES
    ('The Lost Kingdom','James Morgan','An adventure to uncover the secrets of a fallen kingdom.','2026-09-05','Active'),
    ('Curse of Strahd','Sarah Wilson','A gothic horror adventure in the land of Barovia.','2026-10-10','Active'),
    ('Dragon of Icespire Peak','Michael Brown','Adventurers protect a town from a dangerous white dragon.','2026-12-12','Planned');
    INSERT INTO dbo.Players (FirstName,LastName,Email) VALUES
    ('Alex','Johnson','alex@example.com'),('Maria','Lopez','maria@example.com'),
    ('David','Smith','david@example.com'),('Jordan','Williams','jordan@example.com'),('Emily','Carter','emily@example.com');
    INSERT INTO dbo.Characters (PlayerID,CampaignID,CharacterName,Race,CharacterClass,CharacterLevel,MaxHitPoints,CurrentHitPoints) VALUES
    (1,1,'Thorin','Dwarf','Fighter',5,49,42),
    (2,1,'Luna','Elf','Wizard',5,32,28),
    (3,1,'Kael','Tiefling','Rogue',5,38,35),
    (4,2,'Rowan','Human','Paladin',4,40,40),
    (5,2,'Sylvara','Half-Elf','Druid',4,30,25),
    (1,3,'Garrick','Dragonborn','Barbarian',1,15,15);
    INSERT INTO dbo.Sessions (CampaignID,SessionTitle,SessionDate,SessionNotes) VALUES
    (1,'The Beginning','2026-09-05','The party meets at a tavern and accepts their first quest.'),
    (1,'The Forgotten Ruins','2026-09-12','The party explores ancient ruins and discovers a hidden artifact.'),
    (1,'Battle at the Castle','2026-09-19','The party fights the castle guards and rescues a prisoner.'),
    (2,'Arrival in Barovia','2026-10-10','The party enters Barovia and explores the village.'),
    (2,'The Death House','2026-10-17','The party investigates a haunted house and encounters undead creatures.');
    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    THROW;
END CATCH;
GO
