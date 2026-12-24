CREATE TABLE notes (
    id    SERIAL PRIMARY KEY,
    title TEXT NOT NULL
);
INSERT INTO notes (title) VALUES ('My first note');
