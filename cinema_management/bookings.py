# 1. Если сеансов нет - бронировать нельзя
if len(sessions) == 0:
    print("Ошибка: сеансов пока нет! Сначала создайте сеанс.")
    return

print("Доступные сеансы:")
for s in sessions:
    print(f"ID: {s['id']} | Фильм ID: {s['movie_id']} | Зал ID: {s['hall_id']} | Дата: {s['date']} | Время: {s['time']}")

try:
    session_id = int(input("ID сеанса: "))
except ValueError:
    print("Ошибка: введи число!")
    return

# 2. Ищем сеанс
session = None
for s in sessions:
    if s["id"] == session_id:
        session = s
        break

if session is None:
    print("Ошибка: сеанс с таким ID не найден!")
    return

# 3. Ищем зал этого сеанса по hall_id
hall = None
for h in halls:
    if h["id"] == session["hall_id"]:
        hall = h
        break

if hall is None:
    print("Ошибка: зал для этого сеанса не найден!")
    return

print(f"Зал: {hall['name']} | Рядов: {hall['rows']} | Мест в ряду: {hall['seats_per_row']}")

customer_name = input("Имя клиента: ").strip()
if customer_name == "":
    print("Ошибка: имя клиента не может быть пустым!")
    return

try:
    row = int(input("Номер ряда: "))
    seat = int(input("Номер места: "))
except ValueError:
    print("Ошибка: введи число!")
    return

# 4. Проверка пределов зала
if row < 1 or row > hall["rows"] or seat < 1 or seat > hall["seats_per_row"]:
    print(f"Ошибка: ряд должен быть от 1 до {hall['rows']}, место от 1 до {hall['seats_per_row']}!")
    return

# 5. Проверка - место уже занято?
for b in bookings:
    if b["session_id"] == session_id and b["row"] == row and b["seat"] == seat:
        print("Ошибка: это место уже забронировано на этот сеанс!")
        return

if len(bookings) == 0:
    new_id = 1
else:
    new_id = max(b["id"] for b in bookings) + 1

booking = {
    "id": new_id,
    "session_id": session_id,
    "customer_name": customer_name,
    "row": row,
    "seat": seat
}
bookings.append(booking)
print(f"Бронирование создано! ID: {new_id} | Клиент: {customer_name} | Ряд: {row}, Место: {seat}")
if len(bookings) == 0:
    print("Бронирований пока нет!")
    return

try:
    booking_id = int(input("ID бронирования: "))
except ValueError:
    print("Ошибка: введи число!")
    return

for b in bookings:
    if b["id"] == booking_id:
        bookings.remove(b)
        print("Бронирование отменено!")
        return

print("Ошибка: бронирование с таким ID не найдено!")
while True:
    print("\n=== BOOKINGS ===")
    print("1. Бронировать")
    print("2. Показать бронирования")
    print("3. Отменить бронирование")
    print("0. Выход")
    choice = input("Выбери: ").strip()

    if choice == "1":
        add_booking(bookings, sessions, halls)
    elif choice == "2":
        show_bookings(bookings, sessions)
    elif choice == "3":
        cancel_booking(bookings)
    elif choice == "0":
        break
    else:
        print("Неверный выбор! Введи 1,
