"""
Todo List Application - Base Code

Cette application de gestion de tâches sera enrichie pendant le workshop.
Chaque participant implémentera une feature différente.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class Priority(Enum):
    """Priorité d'une tâche."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Task:
    """Représente une tâche."""

    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    # TODO: priority sera implémentée par Participant 1
    # TODO: due_date sera implémentée par Participant 2
    # TODO: tags sera implémentée par Participant 3
    # TODO: assignee sera implémentée par Participant 4


class TodoList:
    """Gestionnaire de tâches."""

    def __init__(self):
        self._tasks: list[Task] = []

    def add(self, task: Task) -> Task:
        """Ajoute une tâche à la liste."""
        self._tasks.append(task)
        return task

    def remove(self, title: str) -> bool:
        """Supprime une tâche par son titre."""
        for i, task in enumerate(self._tasks):
            if task.title == title:
                self._tasks.pop(i)
                return True
        return False

    def get(self, title: str) -> Task | None:
        """Récupère une tâche par son titre."""
        for task in self._tasks:
            if task.title == title:
                return task
        return None

    def list_all(self) -> list[Task]:
        """Retourne toutes les tâches."""
        return self._tasks.copy()

    def list_completed(self) -> list[Task]:
        """Retourne les tâches terminées."""
        return [t for t in self._tasks if t.completed]

    def list_pending(self) -> list[Task]:
        """Retourne les tâches en cours."""
        return [t for t in self._tasks if not t.completed]

    def complete(self, title: str) -> bool:
        """Marque une tâche comme terminée."""
        task = self.get(title)
        if task:
            task.completed = True
            return True
        return False

    def count(self) -> dict[str, int]:
        """Retourne le nombre de tâches par statut."""
        return {
            "total": len(self._tasks),
            "completed": len(self.list_completed()),
            "pending": len(self.list_pending()),
        }

    # =========================================================================
    # FEATURES À IMPLÉMENTER PAR LES PARTICIPANTS
    # =========================================================================

    # --- PARTICIPANT 1: Priorités ---
    # def list_by_priority(self, priority: Priority) -> list[Task]:
    #     """Filtre les tâches par priorité."""
    #     pass

    # def list_sorted_by_priority(self) -> list[Task]:
    #     """Retourne les tâches triées par priorité (HIGH -> LOW)."""
    #     pass

    # --- PARTICIPANT 2: Dates d'échéance ---
    # def list_overdue(self) -> list[Task]:
    #     """Retourne les tâches en retard."""
    #     pass

    # def list_due_today(self) -> list[Task]:
    #     """Retourne les tâches dues aujourd'hui."""
    #     pass

    # --- PARTICIPANT 3: Tags ---
    # def list_by_tag(self, tag: str) -> list[Task]:
    #     """Filtre les tâches par tag."""
    #     pass

    # def get_all_tags(self) -> set[str]:
    #     """Retourne tous les tags utilisés."""
    #     pass

    # --- PARTICIPANT 4: Assignation ---
    # def list_by_assignee(self, assignee: str) -> list[Task]:
    #     """Filtre les tâches par personne assignée."""
    #     pass

    # def get_workload(self) -> dict[str, int]:
    #     """Retourne le nombre de tâches par personne."""
    #     pass
