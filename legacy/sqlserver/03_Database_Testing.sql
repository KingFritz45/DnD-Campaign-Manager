-- D&D Campaign Manager | Constraint tests
-- Run on the development database after setup. Each test rolls back.
-- Requires the original sample records. Identity gaps are possible.
USE DnDCampaignDB;
GO
SET XACT_ABORT OFF;
IF NOT EXISTS (SELECT 1 FROM dbo.Characters WHERE CharacterID = 1)
   OR NOT EXISTS (SELECT 1 FROM dbo.Campaigns WHERE CampaignID = 1)
   OR NOT EXISTS (SELECT 1 FROM dbo.Players WHERE Email = 'alex@example.com')
    THROW 50002, 'Required sample records are missing.', 1;
GO

-- Invalid level
BEGIN TRY
    BEGIN TRANSACTION;
    UPDATE dbo.Characters SET CharacterLevel = 25 WHERE CharacterID = 1;
    ROLLBACK TRANSACTION;
    SELECT 'Invalid level' AS TestName, 'FAIL: invalid operation accepted' AS Result;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    SELECT 'Invalid level' AS TestName,
           CASE WHEN ERROR_NUMBER() IN (547) THEN 'PASS' ELSE 'FAIL: unexpected error' END AS Result,
           ERROR_MESSAGE() AS Details;
END CATCH;
GO

-- Negative HP
BEGIN TRY
    BEGIN TRANSACTION;
    UPDATE dbo.Characters SET CurrentHitPoints = -10 WHERE CharacterID = 1;
    ROLLBACK TRANSACTION;
    SELECT 'Negative HP' AS TestName, 'FAIL: invalid operation accepted' AS Result;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    SELECT 'Negative HP' AS TestName,
           CASE WHEN ERROR_NUMBER() IN (547) THEN 'PASS' ELSE 'FAIL: unexpected error' END AS Result,
           ERROR_MESSAGE() AS Details;
END CATCH;
GO

-- Excessive HP
BEGIN TRY
    BEGIN TRANSACTION;
    UPDATE dbo.Characters SET CurrentHitPoints = MaxHitPoints + 1 WHERE CharacterID = 1;
    ROLLBACK TRANSACTION;
    SELECT 'Excessive HP' AS TestName, 'FAIL: invalid operation accepted' AS Result;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    SELECT 'Excessive HP' AS TestName,
           CASE WHEN ERROR_NUMBER() IN (547) THEN 'PASS' ELSE 'FAIL: unexpected error' END AS Result,
           ERROR_MESSAGE() AS Details;
END CATCH;
GO

-- Duplicate email
BEGIN TRY
    BEGIN TRANSACTION;
    INSERT INTO dbo.Players (FirstName,LastName,Email) VALUES ('Test','Player','alex@example.com');
    ROLLBACK TRANSACTION;
    SELECT 'Duplicate email' AS TestName, 'FAIL: invalid operation accepted' AS Result;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    SELECT 'Duplicate email' AS TestName,
           CASE WHEN ERROR_NUMBER() IN (2601,2627) THEN 'PASS' ELSE 'FAIL: unexpected error' END AS Result,
           ERROR_MESSAGE() AS Details;
END CATCH;
GO

-- Invalid player relationship
BEGIN TRY
    BEGIN TRANSACTION;
    UPDATE dbo.Characters SET PlayerID = -1 WHERE CharacterID = 1;
    ROLLBACK TRANSACTION;
    SELECT 'Invalid player relationship' AS TestName, 'FAIL: invalid operation accepted' AS Result;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    SELECT 'Invalid player relationship' AS TestName,
           CASE WHEN ERROR_NUMBER() IN (547) THEN 'PASS' ELSE 'FAIL: unexpected error' END AS Result,
           ERROR_MESSAGE() AS Details;
END CATCH;
GO

-- Invalid campaign status
BEGIN TRY
    BEGIN TRANSACTION;
    UPDATE dbo.Campaigns SET Status = 'Unknown' WHERE CampaignID = 1;
    ROLLBACK TRANSACTION;
    SELECT 'Invalid campaign status' AS TestName, 'FAIL: invalid operation accepted' AS Result;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    SELECT 'Invalid campaign status' AS TestName,
           CASE WHEN ERROR_NUMBER() IN (547) THEN 'PASS' ELSE 'FAIL: unexpected error' END AS Result,
           ERROR_MESSAGE() AS Details;
END CATCH;
GO

-- Verify automated Python test cleanup.
SELECT (SELECT COUNT(*) FROM dbo.Campaigns WHERE CampaignName LIKE 'TEST %') AS TestCampaigns,
       (SELECT COUNT(*) FROM dbo.Players WHERE Email LIKE 'test-%@example.com') AS TestPlayers,
       (SELECT COUNT(*) FROM dbo.Characters WHERE CharacterName LIKE 'TEST %') AS TestCharacters,
       (SELECT COUNT(*) FROM dbo.Sessions WHERE SessionTitle LIKE 'TEST %') AS TestSessions;
