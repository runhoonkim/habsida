# Deployment Documentation

## 1. Deployment Overview

The Orders API was deployed to an AWS Lightsail instance using Docker Compose.

- **Application:** Orders API
- **Hosting:** AWS Lightsail
- **Containerization:** Docker and Docker Compose
- **Backend:** FastAPI
- **Database:** PostgreSQL with pgvector
- **Public API URL:** http://3.37.111.91:8000
- **Swagger UI:** http://3.37.111.91:8000/docs

## 2. Deployment Process

The application was deployed and updated using the following steps:

1. Developed and modified the application locally.
2. Committed and pushed the changes to the standalone `orders-api` GitHub repository.
3. Connected to the AWS Lightsail instance using SSH.
4. Pulled the latest source code from GitHub.
5. Rebuilt and restarted the application using Docker Compose.

Commands executed on the AWS server:

```bash
cd ~/orders-api

git pull origin main

docker compose up -d --build
```

## 3. Live Swagger UI

The Swagger UI is publicly accessible at:

http://3.37.111.91:8000/docs

The following screenshot shows the live Swagger UI served by the AWS Lightsail instance.

![alt text](image.png)

## 4. Docker Container Status

The following command was used to verify the running containers:

```bash
docker compose ps
```

Server output:

```text
NAME        IMAGE                    COMMAND                  SERVICE   CREATED          STATUS                  PORTS
app-api-1   app-api                  "uvicorn app.main:ap…"   api       13 minutes ago   Up 13 minutes           0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp
app-db-1    pgvector/pgvector:pg16   "docker-entrypoint.s…"   db        20 hours ago     Up 20 hours (healthy)   5432/tcp
```

Both application services should be running:

- **API:** Running
- **Database:** Running and healthy

## 5. Redeployment Update

The application was updated by modifying the database initialization and seeding scripts:

- **create_tables.py:** Used to initialize database tables through SQLAlchemy models.
- **seed_tables.py:** Updated to load `PASSWORD_HASH` from the `.env` environment configuration instead of hardcoding the hash in the source code.
- **main.py:** Added a /deployment-check endpoint to verify that a newly deployed version of the API is running. It returns a JSON response containing the deployment status and version identifier (update-1).  

The updated source code was pushed to GitHub and redeployed on AWS using:

```bash
git pull origin main
docker compose up -d --build
```

## 6. Database Persistence Verification

To verify that existing database data survived the redeployment, row counts were recorded before and after the update.

The following SQL queries were executed against the PostgreSQL database:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```
```sql
SELECT COUNT(*) FROM users;
SELECT COUNT(*) FROM products;
SELECT COUNT(*) FROM orders;
SELECT COUNT(*) FROM documents;
```

### Before and After Redeployment

| Table | Before | After |
|---|---:|---:|
| users | 1,000 | 1,000 |
| products | 200 | 200 |
| orders | 30,000 | 30,000 |
| documents | 30 | 30 |

**Verification result:**

The PostgreSQL database uses a Docker named volume (`orders_data`) mounted at `/var/lib/postgresql/data`. This allows database files to persist independently of the API container and its Docker image.

The redeployment replaced the application container without intentionally removing the database volume.

## 7. Conclusion

The Orders API was successfully deployed and updated on AWS Lightsail.

The live Swagger UI was accessible through the public IP address, and Docker Compose was used to rebuild and restart the application.

Database persistence was verified by comparing table row counts before and after redeployment.