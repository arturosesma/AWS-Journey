-- Mini DNS: which address belongs to each local name
-- PostgreSQL runs this file only the first time, when the database is empty.

CREATE TABLE domains (
    name    TEXT PRIMARY KEY,   -- the name you type
    address TEXT NOT NULL       -- where the browser must go
);

INSERT INTO domains (name, address) VALUES
    ('books.local',  'http://localhost:5001'),
    ('games.local',  'http://localhost:5002'),
    ('lavie.local',  'http://localhost:5003'),
    ('pizza.local',  'http://localhost:5004'),
    ('tacos.local',  'http://localhost:5005'),
    ('travel.local', 'http://localhost:5006');
