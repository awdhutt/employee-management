# Employee Management System

## Local (Windows)
1. Create venv:
   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install deps:
   ```powershell
   pip install -r requirements.txt
   ```
3. Configure DB: create database and table:
   ```sql
   CREATE DATABASE emp_db;
   USE emp_db;
   CREATE TABLE employees (
     emp_id INT PRIMARY KEY,
     name VARCHAR(100) NOT NULL,
     role VARCHAR(100) NOT NULL,
     salary DECIMAL(10,2) NOT NULL,
     email VARCHAR(255)
   );
   ```
4. Copy `.env.example` to `.env` and fill your values.
5. Run API:
   ```powershell
   uvicorn app.fastapi_app:app --reload --port 8000
   ```
6. Open UI: http://localhost:8000 and docs: http://localhost:8000/docs

## Docker (local, with MySQL)
```powershell
docker compose up -d --build
# Initialize table once:
docker exec -it emp_mysql mysql -uroot -prootpass -e "CREATE TABLE IF NOT EXISTS emp_db.employees (emp_id INT PRIMARY KEY, name VARCHAR(100) NOT NULL, role VARCHAR(100) NOT NULL, salary DECIMAL(10,2) NOT NULL, email VARCHAR(255));"
```

## Production (AWS EC2 + RDS)
- Edit `docker-compose.prod.yml` envs with your RDS details.
- On EC2:
  ```bash
  docker compose -f docker-compose.prod.yml up -d --build
  ```
- Access via EC2 public IP on port 80.
