-- Seed data for testing
-- Run manually: docker compose exec postgres psql -U postgres -d db-lab-8 -f /docker-entrypoint-initdb.d/seed.sql

INSERT INTO item (id, title, type, parent_id, description, attributes, created_at) VALUES
    (1, 'Lab 1', 'module', NULL, 'First lab', '{}', '2026-03-28 12:02:39.143557'),
    (2, 'Lab 1 - Task 1', 'lesson', 1, 'Task 1', '{}', '2026-03-28 12:02:52.525536'),
    (3, 'Lab 1 - Task 2', 'lesson', 1, 'Task 2', '{}', '2026-03-28 12:02:52.525536')
ON CONFLICT (id) DO NOTHING;
