import storage
import logic


def print_tasks(tasks: list[dict]) -> None:
    if not tasks:
        print("\nЗадач не найдено.")
        return

    print("\n" + "-" * 75)
    print(f"{'ID':<4} | {'Название':<25} | {'Категория':<12} | {'Дедлайн':<10} | {'Статус'}")
    print("-" * 75)
    for t in tasks:
        overdue_mark = " [ПРОСРОЧЕНО]" if logic.is_overdue(t) else ""
        print(f"{t['id']:<4} | {t['title']:<25} | {t['category']:<12} | {t['deadline']:<10} | {t['status']}{overdue_mark}")
    print("-" * 75)


def main() -> None:
    storage.init_db()

    while True:
        print("\n1. Показать все задачи")
        print("2. Добавить задачу")
        print("3. Изменить статус задачи")
        print("4. Поиск по слову")
        print("5. Выгрузить отчёт в CSV")
        print("0. Выход")

        choice = input("\nВыберите действие: ").strip()

        if choice == "1":
            print_tasks(storage.get_all_tasks())

        elif choice == "2":
            title = input("Название задачи: ").strip()
            category = input("Категория (Учеба/Работа/Личное): ").strip() or "Общее"
            deadline = input("Дедлайн (ГГГГ-ММ-ДД): ").strip()

            if not title or not logic.validate_date(deadline):
                print("Ошибка: пустое название или неверный формат даты.")
                continue

            storage.add_task_to_db(title, category, deadline)
            print("Задача добавлена.")

        elif choice == "3":
            try:
                task_id = int(input("Введите ID задачи: "))
            except ValueError:
                print("Ошибка: ID должен быть числом.")
                continue

            print(f"Доступные статусы: {', '.join(logic.VALID_STATUSES)}")
            new_status = input("Новый статус: ").strip()

            if new_status not in logic.VALID_STATUSES:
                print("Ошибка: недопустимый статус.")
                continue

            if storage.update_task_status(task_id, new_status):
                print("Статус обновлён.")
            else:
                print("Задача с таким ID не найдена.")

        elif choice == "4":
            query = input("Введите слово для поиска: ")
            found = logic.filter_tasks(storage.get_all_tasks(), query=query)
            print_tasks(found)

        elif choice == "5":
            tasks = storage.get_all_tasks()
            storage.export_to_csv(tasks)
            print("Отчёт сохранён в файл report.csv.")

        elif choice == "0":
            break


if __name__ == "__main__":
    main()
