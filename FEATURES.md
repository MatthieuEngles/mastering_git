# Features à implémenter

Chaque participant implémente une feature sur l'application Todo List.

---

## Feature 1 : Priorités (Participant 1)

### Objectif
Ajouter un système de priorité aux tâches.

### Modifications à faire

#### 1. Modifier `Task` dans `src/todo.py`
```python
@dataclass
class Task:
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    priority: Priority = Priority.MEDIUM  # <- Ajouter
```

#### 2. Implémenter les méthodes dans `TodoList`
```python
def list_by_priority(self, priority: Priority) -> list[Task]:
    """Filtre les tâches par priorité."""
    return [t for t in self._tasks if t.priority == priority]

def list_sorted_by_priority(self) -> list[Task]:
    """Retourne les tâches triées par priorité (HIGH -> MEDIUM -> LOW)."""
    priority_order = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
    return sorted(self._tasks, key=lambda t: priority_order[t.priority])
```

#### 3. Ajouter les tests dans `tests/test_todo.py`
```python
class TestPriority:
    def test_list_by_priority(self):
        todo = TodoList()
        todo.add(Task(title="High", priority=Priority.HIGH))
        todo.add(Task(title="Low", priority=Priority.LOW))

        high_tasks = todo.list_by_priority(Priority.HIGH)
        assert len(high_tasks) == 1
        assert high_tasks[0].title == "High"

    def test_list_sorted_by_priority(self):
        todo = TodoList()
        todo.add(Task(title="Low", priority=Priority.LOW))
        todo.add(Task(title="High", priority=Priority.HIGH))
        todo.add(Task(title="Medium", priority=Priority.MEDIUM))

        sorted_tasks = todo.list_sorted_by_priority()
        assert sorted_tasks[0].title == "High"
        assert sorted_tasks[1].title == "Medium"
        assert sorted_tasks[2].title == "Low"
```

### Critères de validation
- [ ] Les tests passent
- [ ] Le code est formaté (Black)
- [ ] Pas d'erreur de linting (Ruff)
- [ ] Message de commit valide

---

## Feature 2 : Dates d'échéance (Participant 2)

### Objectif
Ajouter une date d'échéance aux tâches et pouvoir filtrer les tâches en retard.

### Modifications à faire

#### 1. Modifier `Task` dans `src/todo.py`
```python
from datetime import datetime, date

@dataclass
class Task:
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    due_date: date | None = None  # <- Ajouter
```

#### 2. Implémenter les méthodes dans `TodoList`
```python
def list_overdue(self) -> list[Task]:
    """Retourne les tâches en retard (non complétées et date dépassée)."""
    today = date.today()
    return [
        t for t in self._tasks
        if t.due_date and t.due_date < today and not t.completed
    ]

def list_due_today(self) -> list[Task]:
    """Retourne les tâches dues aujourd'hui."""
    today = date.today()
    return [t for t in self._tasks if t.due_date == today]
```

#### 3. Ajouter les tests
```python
from datetime import date, timedelta

class TestDueDate:
    def test_list_overdue(self):
        todo = TodoList()
        yesterday = date.today() - timedelta(days=1)
        tomorrow = date.today() + timedelta(days=1)

        todo.add(Task(title="En retard", due_date=yesterday))
        todo.add(Task(title="Futur", due_date=tomorrow))

        overdue = todo.list_overdue()
        assert len(overdue) == 1
        assert overdue[0].title == "En retard"

    def test_list_due_today(self):
        todo = TodoList()
        today = date.today()

        todo.add(Task(title="Aujourd'hui", due_date=today))
        todo.add(Task(title="Sans date"))

        due_today = todo.list_due_today()
        assert len(due_today) == 1
```

### Critères de validation
- [ ] Les tests passent
- [ ] Le code est formaté (Black)
- [ ] Pas d'erreur de linting (Ruff)
- [ ] Message de commit valide

---

## Feature 3 : Tags (Participant 3)

### Objectif
Ajouter un système de tags pour catégoriser les tâches.

### Modifications à faire

#### 1. Modifier `Task` dans `src/todo.py`
```python
@dataclass
class Task:
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    tags: list[str] = field(default_factory=list)  # <- Ajouter
```

#### 2. Implémenter les méthodes dans `TodoList`
```python
def list_by_tag(self, tag: str) -> list[Task]:
    """Filtre les tâches par tag."""
    return [t for t in self._tasks if tag in t.tags]

def get_all_tags(self) -> set[str]:
    """Retourne tous les tags utilisés."""
    tags = set()
    for task in self._tasks:
        tags.update(task.tags)
    return tags
```

#### 3. Ajouter les tests
```python
class TestTags:
    def test_list_by_tag(self):
        todo = TodoList()
        todo.add(Task(title="Bug", tags=["urgent", "bug"]))
        todo.add(Task(title="Feature", tags=["feature"]))

        urgent = todo.list_by_tag("urgent")
        assert len(urgent) == 1
        assert urgent[0].title == "Bug"

    def test_get_all_tags(self):
        todo = TodoList()
        todo.add(Task(title="T1", tags=["a", "b"]))
        todo.add(Task(title="T2", tags=["b", "c"]))

        tags = todo.get_all_tags()
        assert tags == {"a", "b", "c"}
```

### Critères de validation
- [ ] Les tests passent
- [ ] Le code est formaté (Black)
- [ ] Pas d'erreur de linting (Ruff)
- [ ] Message de commit valide

---

## Feature 4 : Assignation (Participant 4)

### Objectif
Permettre d'assigner des tâches à des personnes.

### Modifications à faire

#### 1. Modifier `Task` dans `src/todo.py`
```python
@dataclass
class Task:
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    assignee: str | None = None  # <- Ajouter
```

#### 2. Implémenter les méthodes dans `TodoList`
```python
def list_by_assignee(self, assignee: str) -> list[Task]:
    """Filtre les tâches par personne assignée."""
    return [t for t in self._tasks if t.assignee == assignee]

def get_workload(self) -> dict[str, int]:
    """Retourne le nombre de tâches non complétées par personne."""
    workload: dict[str, int] = {}
    for task in self._tasks:
        if task.assignee and not task.completed:
            workload[task.assignee] = workload.get(task.assignee, 0) + 1
    return workload
```

#### 3. Ajouter les tests
```python
class TestAssignee:
    def test_list_by_assignee(self):
        todo = TodoList()
        todo.add(Task(title="T1", assignee="Alice"))
        todo.add(Task(title="T2", assignee="Bob"))
        todo.add(Task(title="T3", assignee="Alice"))

        alice_tasks = todo.list_by_assignee("Alice")
        assert len(alice_tasks) == 2

    def test_get_workload(self):
        todo = TodoList()
        todo.add(Task(title="T1", assignee="Alice"))
        todo.add(Task(title="T2", assignee="Alice"))
        todo.add(Task(title="T3", assignee="Bob"))
        todo.add(Task(title="T4", assignee="Alice", completed=True))

        workload = todo.get_workload()
        assert workload["Alice"] == 2  # T4 est complétée, ne compte pas
        assert workload["Bob"] == 1
```

### Critères de validation
- [ ] Les tests passent
- [ ] Le code est formaté (Black)
- [ ] Pas d'erreur de linting (Ruff)
- [ ] Message de commit valide

---

## Workflow pour chaque feature

```bash
# 1. Créer la branche
git checkout -b feature/<prenom>-<feature>

# 2. Implémenter la feature
# ... coder ...

# 3. Vérifier le formatage
black src tests
ruff check src tests

# 4. Lancer les tests
pytest -v

# 5. Commit (le hook vérifie le format)
git add .
git commit -m "feat(todo): add <feature> support"

# 6. Push et créer la PR
git push -u origin feature/<prenom>-<feature>
```
