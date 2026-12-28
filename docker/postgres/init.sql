\getenv app_user DB_USER
\getenv app_password DB_PASSWORD
\getenv db_name POSTGRES_DB

BEGIN;

CREATE ROLE :"app_user" WITH LOGIN PASSWORD :'app_password';

CREATE SCHEMA identity AUTHORIZATION :"app_user";
CREATE SCHEMA tasks AUTHORIZATION :"app_user";

GRANT CONNECT ON DATABASE :"db_name" TO :"app_user";
GRANT USAGE, CREATE ON SCHEMA public TO :"app_user";

COMMIT;
