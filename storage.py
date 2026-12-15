import storage


def test_add_and_get_tasks(tmp_path):
    test_db = tmp_path / "test_tasks.db"
    storage.init_db(test_db)

    storage.add_task_to_db("Сдать проект", "Учеба", "2026-12-20", db_path=test_db)
    tasks = storage.get_all_tasks(db_path=test_db)

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Сдать проект"
    assert tasks[0]["status"] == "Новая"


def test_update_task_status(tmp_path):
    test_db = tmp_path / "test_tasks.db"
    storage.init_db(test_db)
    storage.add_task_to_db("Написать тесты", "Код", "2026-12-21", db_path=test_db)

    tasks = storage.get_all_tasks(db_path=test_db)
    task_id = tasks[0]["id"]

    updated = storage.update_task_status(task_id, "Готово", db_path=test_db)
    assert updated is True

    updated_tasks = storage.get_all_tasks(db_path=test_db)
    assert updated_tasks[0]["status"] == "Готово"


def test_export_to_csv(tmp_path):
    csv_file = tmp_path / "test_report.csv"
    sample_tasks = [
        {"id": 1, "title": "Тест CSV", "category": "Учеба", "deadline": "2026-12-25", "status": "Новая"}
    ]

    storage.export_to_csv(sample_tasks, filename=str(csv_file))

    assert csv_file.exists()
    content = csv_file.read_text(encoding="utf-8-sig")
    assert "Тест CSV" in content
