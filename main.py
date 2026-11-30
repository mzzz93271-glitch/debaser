import os
import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from dotenv import load_dotenv

load_dotenv() # Загружаем переменные из файла .env

# Настройка шрифта для русского языка в графиках
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']
plt.rcParams['axes.unicode_minus'] = False

def get_data_from_db():
    """Подключается к БД и забирает данные для графиков"""
    try:
        conn = psycopg2.connect(
           host=os.getenv("DB_HOST"),
              user=os.getenv("DB_USER"),
              password=os.getenv("DB_PASSWORD"),
              port=os.getenv("DB_PORT"),
              dbname=os.getenv("DB_NAME")
        )
        
        # Запрос 1: Выручка по кофейням (для столбчатой диаграммы)
        query_shops = """
            SELECT cs.address AS "Кофейня", SUM(s.total_price) AS "Выручка"
            FROM sales s
            JOIN coffee_shops cs ON s.shop_id = cs.id
            GROUP BY cs.address
            ORDER BY "Выручка" DESC;
        """
        df_shops = pd.read_sql(query_shops, conn)

        # Запрос 2: Топ-5 товаров по количеству продаж (для круговой диаграммы)
        query_menu = """
            SELECT m.name AS "Товар", SUM(s.quantity) AS "Продано"
            FROM sales s
            JOIN menu m ON s.menu_id = m.id
            GROUP BY m.name
            ORDER BY "Продано" DESC
            LIMIT 5;
        """
        df_menu = pd.read_sql(query_menu, conn)

        # Запрос 3: Рейтинг бариста по выручке (для горизонтальной диаграммы)
        query_workers = """
            SELECT w.name AS "Сотрудник", SUM(s.total_price) AS "Выручка"
            FROM sales s
            JOIN workers w ON s.worker_id = w.id
            GROUP BY w.name
            ORDER BY "Выручка" ASC; 
        """
        df_workers = pd.read_sql(query_workers, conn)

        conn.close()
        return df_shops, df_menu, df_workers

    except Exception as e:
        print(f"Ошибка подключения к БД: {e}")
        return None, None, None

def draw_dashboard():
    df_shops, df_menu, df_workers = get_data_from_db()
    if df_shops is None:
        return

    # Создаем окно и сетку (GridSpec) для размещения графиков
    fig = plt.figure(figsize=(14, 8))
    fig.suptitle('Дашборд сети кофеен "CoffeeTime"', fontsize=20, fontweight='bold')
    
    # Сетка 2x2. Верхний левый - выручка, верхний правый - товары, нижний широкий - бариста
    gs = GridSpec(2, 2, figure=fig, hspace=0.4, wspace=0.3)

    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[1, :]) # Занимает всю нижнюю строку

    # --- График 1: Выручка по кофейням (Столбики) ---
    ax1.bar(df_shops['Кофейня'], df_shops['Выручка'], color='skyblue', edgecolor='black')
    ax1.set_title('Выручка по точкам')
    ax1.set_ylabel('Сумма (руб.)')
    ax1.tick_params(axis='x', rotation=15) # Наклоняем подписи, чтобы влезли
    # Добавляем цифры над столбиками
    for i, v in enumerate(df_shops['Выручка']):
        ax1.text(i, v + 50, str(v), ha='center', fontweight='bold')

    # --- График 2: Популярность товаров (Круговая) ---
    ax2.pie(df_menu['Продано'], labels=df_menu['Товар'], autopct='%1.1f%%', 
            colors=['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0'], startangle=90)
    ax2.set_title('Топ-5 товаров по количеству продаж')

    # --- График 3: Рейтинг бариста (Горизонтальные столбики) ---
    bars = ax3.barh(df_workers['Сотрудник'], df_workers['Выручка'], color='lightgreen', edgecolor='black')
    ax3.set_title('Выручка сотрудников')
    ax3.set_xlabel('Сумма (руб.)')
    # Пишем сумму справа от каждого столбика
    for bar in bars:
        width = bar.get_width()
        ax3.text(width + 50, bar.get_y() + bar.get_height()/2, 
                 f'{width} руб.', ha='left', va='center', fontweight='bold')

    # Показываем окно с графиками
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    draw_dashboard()
