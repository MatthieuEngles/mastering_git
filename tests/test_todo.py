"""Tests pour l'application Todo List."""

import pytest

from src.todo import Task, TodoList


class TestTask:
    """Tests pour la classe Task."""

    def test_create_task_with_title(self):
        task = Task(title="Ma tâche")
        assert task.title == "Ma tâche"
        assert task.completed is False

    def test_create_task_with_description(self):
        task = Task(title="Ma tâche", description="Une description")
        assert task.description == "Une description"


class TestTodoList:
    """Tests pour la classe TodoList."""

    @pytest.fixture
    def todo_list(self):
        """Fixture: liste de tâches vide."""
        return TodoList()

    @pytest.fixture
    def todo_list_with_tasks(self, todo_list):
        """Fixture: liste avec 3 tâches."""
        todo_list.add(Task(title="Tâche 1"))
        todo_list.add(Task(title="Tâche 2"))
        todo_list.add(Task(title="Tâche 3", completed=True))
        return todo_list

    def test_add_task(self, todo_list):
        task = Task(title="Nouvelle tâche")
        result = todo_list.add(task)
        assert result == task
        assert len(todo_list.list_all()) == 1

    def test_remove_task(self, todo_list_with_tasks):
        assert todo_list_with_tasks.remove("Tâche 1") is True
        assert len(todo_list_with_tasks.list_all()) == 2

    def test_remove_nonexistent_task(self, todo_list):
        assert todo_list.remove("N'existe pas") is False

    def test_get_task(self, todo_list_with_tasks):
        task = todo_list_with_tasks.get("Tâche 2")
        assert task is not None
        assert task.title == "Tâche 2"

    def test_get_nonexistent_task(self, todo_list):
        assert todo_list.get("N'existe pas") is None

    def test_list_all(self, todo_list_with_tasks):
        tasks = todo_list_with_tasks.list_all()
        assert len(tasks) == 3

    def test_list_completed(self, todo_list_with_tasks):
        completed = todo_list_with_tasks.list_completed()
        assert len(completed) == 1
        assert completed[0].title == "Tâche 3"

    def test_list_pending(self, todo_list_with_tasks):
        pending = todo_list_with_tasks.list_pending()
        assert len(pending) == 2

    def test_complete_task(self, todo_list_with_tasks):
        assert todo_list_with_tasks.complete("Tâche 1") is True
        task = todo_list_with_tasks.get("Tâche 1")
        assert task.completed is True

    def test_complete_nonexistent_task(self, todo_list):
        assert todo_list.complete("N'existe pas") is False

    def test_count(self, todo_list_with_tasks):
        count = todo_list_with_tasks.count()
        assert count["total"] == 3
        assert count["completed"] == 1
        assert count["pending"] == 2


# =============================================================================
# TESTS À IMPLÉMENTER PAR LES PARTICIPANTS
# =============================================================================

# --- PARTICIPANT 1: Tests pour les priorités ---
# class TestPriority:
#     def test_list_by_priority(self):
#         pass
#
#     def test_list_sorted_by_priority(self):
#         pass


# --- PARTICIPANT 2: Tests pour les dates d'échéance ---
# class TestDueDate:
#     def test_list_overdue(self):
#         pass
#
#     def test_list_due_today(self):
#         pass


# --- PARTICIPANT 3: Tests pour les tags ---
# class TestTags:
#     def test_list_by_tag(self):
#         pass
#
#     def test_get_all_tags(self):
#         pass


# --- PARTICIPANT 4: Tests pour l'assignation ---
# class TestAssignee:
#     def test_list_by_assignee(self):
#         pass
#
#     def test_get_workload(self):
#         pass
