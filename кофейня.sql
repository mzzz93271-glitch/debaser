-- 1. Таблица кофеен
CREATE TABLE coffee_shops (
    id SERIAL PRIMARY KEY,
    address VARCHAR(200) NOT NULL,
    phone VARCHAR(20)
);

-- 2. Таблица меню
CREATE TABLE menu (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price NUMERIC(10, 2) NOT NULL,
    category VARCHAR(50)
);

-- 3. Таблица сотрудников
CREATE TABLE workers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    position VARCHAR(50) NOT NULL,
    work_days VARCHAR(50),
    shop_id INT REFERENCES coffee_shops(id)
);

-- 4. Таблица клиентов
CREATE TABLE clients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20)
);

-- 5. Таблица остатков (ингредиенты)
CREATE TABLE inventory (
    id SERIAL PRIMARY KEY,
    shop_id INT REFERENCES coffee_shops(id),
    ingredient_name VARCHAR(100) NOT NULL,
    quantity NUMERIC(10, 2) NOT NULL,
    unit VARCHAR(20)
);

-- 6. Таблица продаж
CREATE TABLE sales (
    id SERIAL PRIMARY KEY,
    shop_id INT REFERENCES coffee_shops(id),
    worker_id INT REFERENCES workers(id),
    client_id INT REFERENCES clients(id),
    menu_id INT REFERENCES menu(id),
    quantity INT NOT NULL,
    total_price NUMERIC(10, 2) NOT NULL,
    sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ТЕСТОВЫЕ ДАННЫЕ
INSERT INTO coffee_shops (address, phone) VALUES 
('ул. Ленина, д. 10 (Центр)', '8-800-111-22-33'),
('ТЦ "Галерея", 2 этаж', '8-800-111-22-44'),
('пр. Мира, д. 45', '8-800-111-22-55');

INSERT INTO menu (name, price, category) VALUES 
('Американо', 150.00, 'Напиток'),
('Капучино', 200.00, 'Напиток'),
('Латте', 220.00, 'Напиток'),
('Круассан', 180.00, 'Еда');

INSERT INTO workers (name, position, shop_id, work_days) VALUES 
('Анна', 'Бариста', 1, 'Пн-Пт'),
('Олег', 'Бариста', 2, 'Сб-Вс');

INSERT INTO clients (name, phone) VALUES 
('Иван', '89001112233'),
('Мария', '89004445566');

INSERT INTO sales (shop_id, worker_id, client_id, menu_id, quantity, total_price) VALUES 
(1, 1, 1, 2, 2, 400.00),
(2, 2, 2, 1, 1, 150.00);
