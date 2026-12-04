CREATE TABLE IF NOT EXISTS films (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    year INTEGER NOT NULL CHECK (year > 0),
    genre VARCHAR(100) NOT NULL,
    director VARCHAR(255) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'planned'
        CHECK (status IN ('watched', 'planned')),
    rating INTEGER
        CHECK (rating BETWEEN 1 AND 10),
    note TEXT,

    CHECK (status = 'watched' OR rating IS NULL)
);