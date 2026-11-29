name = input("Название зала: ").strip()
if name == "":
    print("Ошибка: название зала не может быть пустым!")
    return

try:
    rows = int(input("Количество рядов: "))
    seats_per_row = int(input("Мест в каждом ряду: "))
except ValueError:
    print("Ошибка: введи число!")
    return

if rows <= 0 or seats_per_row <= 0:
    print("Ошибка: количество рядов и мест должно быть больше 0!")
    return

if len(halls) == 0:
    new_id = 1
else:
    new_id = max(h["id"] for h in halls) + 1

hall = {
    "id": new_id,
    "name": name,
    "rows": rows,
    "seats_per_row": seats_per_row
}
halls.append(hall)
print(f"Зал '{name}' добавлен! ID: {new_id}, Вместимость: {rows * seats_per_row}")
if len(halls) == 0:
    print("Залов пока нет! Сначала добавь зал.")
    return

for h in halls:
    capacity = h["rows"] * h["seats_per_row"]
    print(f"ID: {h['id']} | Название: {h['name']} | Рядов: {h['rows']} | Мест в ряду: {h['seats_per_row']} | Вместимость: {capacity} мест")
      if choice == "1":
        add_hall(halls)
    elif choice == "2":
        show_halls(halls)
    elif choice == "0":
        break
    else:
        print("Неверный выбор!")
