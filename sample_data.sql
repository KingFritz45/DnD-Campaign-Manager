    INSERT INTO Campaigns (CampaignName,DungeonMaster,Description,StartDate,Status) VALUES
    ('The Lost Kingdom','James Morgan','An adventure to uncover the secrets of a fallen kingdom.','2026-09-05','Active'),
    ('Curse of Strahd','Sarah Wilson','A gothic horror adventure in the land of Barovia.','2026-10-10','Active'),
    ('Dragon of Icespire Peak','Michael Brown','Adventurers protect a town from a dangerous white dragon.','2026-12-12','Planned');
    INSERT INTO Players (FirstName,LastName,Email) VALUES
    ('Alex','Johnson','alex@example.com'),('Maria','Lopez','maria@example.com'),
    ('David','Smith','david@example.com'),('Jordan','Williams','jordan@example.com'),('Emily','Carter','emily@example.com');
    INSERT INTO Characters (PlayerID,CampaignID,CharacterName,Race,CharacterClass,CharacterLevel,MaxHitPoints,CurrentHitPoints) VALUES
    (1,1,'Thorin','Dwarf','Fighter',5,49,42),
    (2,1,'Luna','Elf','Wizard',5,32,28),
    (3,1,'Kael','Tiefling','Rogue',5,38,35),
    (4,2,'Rowan','Human','Paladin',4,40,40),
    (5,2,'Sylvara','Half-Elf','Druid',4,30,25),
    (1,3,'Garrick','Dragonborn','Barbarian',1,15,15);
    INSERT INTO Sessions (CampaignID,SessionTitle,SessionDate,SessionNotes) VALUES
    (1,'The Beginning','2026-09-05','The party meets at a tavern and accepts their first quest.'),
    (1,'The Forgotten Ruins','2026-09-12','The party explores ancient ruins and discovers a hidden artifact.'),
    (1,'Battle at the Castle','2026-09-19','The party fights the castle guards and rescues a prisoner.'),
    (2,'Arrival in Barovia','2026-10-10','The party enters Barovia and explores the village.'),
    (2,'The Death House','2026-10-17','The party investigates a haunted house and encounters undead creatures.');
