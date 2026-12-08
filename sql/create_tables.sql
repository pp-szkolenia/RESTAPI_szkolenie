DROP TABLE IF EXISTS tasks;
DROP TABLE IF EXISTS users;

CREATE TABLE users
(
    user_id    SERIAL PRIMARY KEY,
    username   VARCHAR(30) NOT NULL,
    email      VARCHAR(120) NOT NULL,
    password   VARCHAR(100) NOT NULL,
    is_admin   BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT now(),

    CONSTRAINT users_username_min_length CHECK (char_length(username) >= 3)
);

CREATE TABLE tasks
(
    task_id      SERIAL PRIMARY KEY,
    title        VARCHAR(50) NOT NULL,
    priority     SMALLINT,
    is_completed BOOLEAN NOT NULL DEFAULT FALSE,
    due_date     DATE,
    owner_id     INTEGER REFERENCES users (user_id) ON DELETE CASCADE,
    created_at   TIMESTAMP NOT NULL DEFAULT now(),

    CONSTRAINT tasks_priority_range CHECK (priority BETWEEN 1 AND 5)
);


INSERT INTO users (username, email, password, is_admin)
VALUES ('admin', 'admin@example.com', 'admin123', TRUE),
       ('anna', 'anna@example.com', 'anna123', FALSE),
       ('bartek', 'bartek@example.com', 'bartek123', FALSE);

INSERT INTO tasks (title, priority, is_completed, due_date, owner_id)
VALUES ('Przygotowac agende', 1, TRUE, '2026-09-01', 1),
       ('Zamowic sale', 3, FALSE, '2026-09-05', 1),
       ('Napisac przyklady', 2, FALSE, NULL, 2),
       ('Sprawdzic srodowisko', 2, TRUE, '2026-08-30', 2),
       ('Zebrac feedback', 5, FALSE, NULL, 3);