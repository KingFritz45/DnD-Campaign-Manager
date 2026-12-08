-- D&D Campaign Manager | Read-only reports
USE DnDCampaignDB;
GO
SELECT DB_NAME() AS CurrentDatabase;
SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_TYPE = 'BASE TABLE' AND TABLE_SCHEMA = 'dbo' ORDER BY TABLE_NAME;
SELECT * FROM dbo.Campaigns ORDER BY CampaignID;
SELECT * FROM dbo.Players ORDER BY PlayerID;
SELECT * FROM dbo.Characters ORDER BY CharacterID;
SELECT * FROM dbo.Sessions ORDER BY SessionID;

-- Characters with their owners and campaigns.
SELECT ch.CharacterName, ch.Race, ch.CharacterClass, ch.CharacterLevel,
       p.FirstName, p.LastName, c.CampaignName
FROM dbo.Characters AS ch
INNER JOIN dbo.Players AS p ON ch.PlayerID = p.PlayerID
INNER JOIN dbo.Campaigns AS c ON ch.CampaignID = c.CampaignID
ORDER BY ch.CharacterID;

-- Session history.
SELECT c.CampaignName, s.SessionTitle, s.SessionDate, s.SessionNotes
FROM dbo.Campaigns AS c
INNER JOIN dbo.Sessions AS s ON c.CampaignID = s.CampaignID
ORDER BY s.SessionDate;

-- Include campaigns with no characters or sessions.
SELECT c.CampaignName, COUNT(ch.CharacterID) AS TotalCharacters
FROM dbo.Campaigns AS c LEFT JOIN dbo.Characters AS ch ON c.CampaignID = ch.CampaignID
GROUP BY c.CampaignID,c.CampaignName ORDER BY c.CampaignID;
SELECT c.CampaignName, COUNT(s.SessionID) AS TotalSessions
FROM dbo.Campaigns AS c LEFT JOIN dbo.Sessions AS s ON c.CampaignID = s.CampaignID
GROUP BY c.CampaignID,c.CampaignName ORDER BY c.CampaignID;

-- Dashboard totals.
SELECT (SELECT COUNT(*) FROM dbo.Campaigns) AS Campaigns,
       (SELECT COUNT(*) FROM dbo.Players) AS Players,
       (SELECT COUNT(*) FROM dbo.Characters) AS Characters,
       (SELECT COUNT(*) FROM dbo.Sessions) AS Sessions;
