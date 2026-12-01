
SELECT *
FROM tasks
WHERE user_id = 1;


SELECT *
FROM tasks
WHERE status_id = (
    SELECT id
    FROM status
    WHERE name = 'in progress'
);


UPDATE tasks
SET status_id = (
    SELECT id
    FROM status
    WHERE name = 'completed'
)
WHERE id = 1;


SELECT *
FROM users
WHERE NOT EXISTS (
    SELECT 1
    FROM tasks
    WHERE tasks.user_id = users.id
);


INSERT INTO tasks (title, description, status_id, user_id)
VALUES (
    'Learn SQL',
    'Practice SQL queries',
    (SELECT id FROM status WHERE name = 'new'),
    (SELECT id FROM users WHERE id = 1)
);


SELECT *
FROM tasks
WHERE status_id != (
    SELECT id
    FROM status
    WHERE name = 'completed'
);


DELETE FROM tasks
WHERE id = 2;


SELECT *
FROM users
WHERE email LIKE '%@example.com';


UPDATE users
SET fullname = 'Updated User'
WHERE id = 1;


SELECT status_id, COUNT(*) AS task_count
FROM tasks
GROUP BY status_id;


SELECT tasks.title, tasks.description, users.email
FROM tasks
INNER JOIN users ON tasks.user_id = users.id
WHERE users.email LIKE '%@%';


SELECT *
FROM tasks
WHERE description IS NULL;


SELECT users.fullname, tasks.title, tasks.description
FROM users
INNER JOIN tasks ON users.id = tasks.user_id
INNER JOIN status ON tasks.status_id = status.id
WHERE status.name = 'in progress';


SELECT users.id, users.fullname, COUNT(tasks.id) AS task_count
FROM users
LEFT JOIN tasks ON users.id = tasks.user_id
GROUP BY users.id, users.fullname;