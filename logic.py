from datetime import date
import logic


def test_validate_date_valid():
    assert logic.validate_date("2026-12-31") is True


def test_validate_date_invalid():
    assert logic.validate_date("31.12.2026") is False
    assert logic.validate_date("не дата") is False


def test_is_overdue_past_date():
    task = {"title": "Сдать лабу", "deadline": "2026-05-01", "status": "В работе"}
    assert logic.is_overdue(task, today=date(2026, 5, 10)) is True


def test_is_overdue_done_task_never_overdue():
    task = {"title": "Сдать лабу", "deadline": "2026-05-01", "status": "Готово"}
    assert logic.is_overdue(task, today=date(2026, 5, 10)) is False


def test_filter_tasks_by_query():
    tasks = [
        {"title": "Курсовая по Python", "category": "Учеба", "status": "Новая"},
        {"title": "Купить продукты", "category": "Личное", "status": "Новая"},
    ]
    found = logic.filter_tasks(tasks, query="python")
    assert len(found) == 1
    assert found[0]["title"] == "Курсовая по Python"


def test_filter_tasks_empty_result():
    tasks = [{"title": "Курсовая", "category": "Учеба", "status": "Новая"}]
    assert logic.filter_tasks(tasks, query="несуществующее слово") == []
