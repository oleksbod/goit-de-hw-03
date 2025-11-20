# goit-de-hw-03

Домашнє завдання з аналізу даних у PySpark. Проект виконує обробку та аналіз даних про покупки, користувачів та продукти, включаючи розрахунок загальних витрат за категоріями та частки покупок для вікової групи 18-25 років.

## Опис завдання

Проект реалізує аналіз даних про покупки з використанням Apache Spark та PySpark. Робота виконується з трьома CSV-файлами:

-   `users.csv` - дані користувачів (user_id, name, age, email)
-   `purchases.csv` - дані про покупки (purchase_id, user_id, product_id, date, quantity)
-   `products.csv` - інформація про продукти (product_id, product_name, category, price)

## Етапи виконання

### Етап 1: Завантаження даних

![Етап 1: Завантаження даних](screenshots/p1_data.jpg)

### Етап 2: Очистка даних

![Етап 2: Очистка даних](screenshots/p2_clean.jpg)

### Етап 3: Загальна сума покупок за категоріями

![Етап 3: Загальна сума за категоріями](screenshots/p3_category_total.jpg)

### Етап 4: Сума покупок для віку 18-25

![Етап 4: Сума покупок для віку 18-25](screenshots/p4_category_total_18_25.jpg)

### Етап 5: Частка покупок за категоріями

![Етап 5: Частка покупок за категоріями](screenshots/p5_share_18_25.jpg)

### Етап 6: Топ-3 категорії

![Етап 6: Топ-3 категорії](screenshots/p6_top3.jpg)

## Запуск

```bash
python main.py
```

## Структура проекту

```
goit-de-hw-03/
├── data/
│   ├── users.csv
│   ├── purchases.csv
│   └── products.csv
├── screenshots/
│   ├── p1_data.jpg
│   ├── p2_clean.jpg
│   ├── p3_category_total.jpg
│   ├── p4_category_total_18_25.jpg
│   ├── p5_share_18_25.jpg
│   └── p6_top3.jpg
├── main.py
└── README.md
```
