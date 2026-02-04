# Online Shopping System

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
3. Configure DB schema:
   ```sql
   CREATE DATABASE shop_db;
   USE shop_db;
   CREATE TABLE products (
     product_id INT PRIMARY KEY AUTO_INCREMENT,
     name VARCHAR(100) NOT NULL,
     price DECIMAL(10,2) NOT NULL,
     stock INT NOT NULL DEFAULT 0
   );

   CREATE TABLE orders (
     order_id INT PRIMARY KEY AUTO_INCREMENT,
     customer_name VARCHAR(100) NOT NULL,
     total_amount DECIMAL(10,2) NOT NULL,
     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE order_items (
     order_item_id INT PRIMARY KEY AUTO_INCREMENT,
     order_id INT NOT NULL,
     product_id INT NOT NULL,
     quantity INT NOT NULL,
     unit_price DECIMAL(10,2) NOT NULL,
     FOREIGN KEY (order_id) REFERENCES orders(order_id),
     FOREIGN KEY (product_id) REFERENCES products(product_id)
   );
   ```
4. Copy `.env.example` to `.env` and fill values.
5. Run:
   ```powershell
   uvicorn app.fastapi_app:app --reload --port 8001
   ```
6. UI: http://localhost:8001

## Docker (local)
```powershell
docker compose up -d --build
```

## Production (AWS EC2 + RDS)
- Edit `docker-compose.prod.yml` envs with your RDS details.
- On EC2:
  ```bash
  docker compose -f docker-compose.prod.yml up -d --build
  ```
- Access via EC2 public IP on port 80.
