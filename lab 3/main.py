
from database import Database
from table_builder import TableBuilder
from data_types import IntegerType, StringType
from query import SimpleQuery
from joined_table import JoinedTable


# 1. Singleton
db = Database("mydb")
db2 = Database("another_db")

print("Singleton:", db is db2)
print("Назва БД:", db.name)


# 2. Створення таблиці users
users = (
    TableBuilder("users")
    .add_column("id", IntegerType(), nullable=False, primary_key=True)
    .add_column("name", StringType(), nullable=False)
    .add_column("age", IntegerType())
    .build()
)

db.create_table(users)


# 3. Додавання користувачів
users.insert({"name": "Anna", "age": 20})
users.insert({"name": "Oleh", "age": 22})
users.insert({"name": "Maria", "age": 19})

print("\nУсі користувачі:")
for row in users.select():
    print(row.id, row.values)


# 4. Оновлення користувача
users.update(1, {"name": "Olena"})

print("\nПісля оновлення:")
for row in users.select():
    print(row.id, row.values)


# 5. Видалення користувача
users.delete(2)

print("\nПісля видалення:")
for row in users.select():
    print(row.id, row.values)


# 6. Отримання таблиці з бази даних
users = db.get_table("users")
print("\nОтримана таблиця:", users.name)


# 7. SimpleQuery: вибірка за умовою
print("\nКористувачі старші за 19 років:")

result = (
    SimpleQuery(users)
    .select(["name", "age"])
    .where("age", ">", 19)
    .execute()
)

for row in result:
    print(row.values)


# 8. SimpleQuery: сортування
print("\nСортування користувачів за віком:")

result = (
    SimpleQuery(users)
    .select(["name", "age"])
    .order_by("age")
    .execute()
)

for row in result:
    print(row.values)


# 9. Створення таблиці orders із зовнішнім ключем
orders = (
    TableBuilder("orders")
    .add_column("id", IntegerType(), nullable=False, primary_key=True)
    .add_column(
        "user_id",
        IntegerType(),
        nullable=False,
        foreign_key=("users", "id")
    )
    .add_column("product", StringType(), nullable=False)
    .build()
)

db.create_table(orders)


# 10. Додавання замовлень
orders.insert({"user_id": 1, "product": "Laptop"})
orders.insert({"user_id": 1, "product": "Phone"})
orders.insert({"user_id": 3, "product": "Mouse"})

print("\nУсі замовлення:")
for row in orders.select():
    print(row.id, row.values)


# 11. Перевірка FOREIGN KEY під час додавання
try:
    orders.insert({"user_id": 5, "product": "Keyboard"})
except ValueError as error:
    print("\nПомилка зовнішнього ключа:", error)


# 12. Перевірка FOREIGN KEY під час оновлення
try:
    orders.update(1, {"user_id": 5})
except ValueError as error:
    print("\nПомилка оновлення:", error)


# 13. INNER JOIN
joined = JoinedTable(users, orders, "id", "user_id")
result = joined.execute()

print("\nРезультат INNER JOIN:")
for row in result:
    print(row)


# 14. Транзакція: ROLLBACK
print("\n--- Перевірка ROLLBACK ---")

db.begin_transaction()

users = db.get_table("users")
users.update(1, {"age": 25})

print("Під час транзакції:")
print(users.select()[0].values)

db.rollback()

# Отримуємо таблицю повторно після відновлення
users = db.get_table("users")

print("Після скасування транзакції:")
print(users.select()[0].values)


# 15. Транзакція: COMMIT
print("\n--- Перевірка COMMIT ---")

db.begin_transaction()

users = db.get_table("users")
users.update(1, {"age": 21})

print("Під час транзакції:")
print(users.select()[0].values)

db.commit()

users = db.get_table("users")

print("Після підтвердження транзакції:")
print(users.select()[0].values)
