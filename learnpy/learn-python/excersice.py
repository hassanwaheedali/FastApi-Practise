from datetime import date
from enum import StrEnum


class TaskStatus(StrEnum):
    planned = "planned"
    in_progress = "in progress"
    blocked = "blocked"
    done = "done"


def is_overdue(due_date: int, status: bool) -> bool:
    if due_date is None:
        return False
    if status == TaskStatus.done:
        return False
    return due_date < date.today()  # ty:ignore[unsupported-operator]


def next_status(current: TaskStatus) -> TaskStatus:
    match current:
        case TaskStatus.planned:
            return TaskStatus.in_progress
        case TaskStatus.in_progress:
            return TaskStatus.done
        case TaskStatus.blocked:
            return TaskStatus.blocked
        case TaskStatus.done:
            return TaskStatus.done
        case _:
            raise ValueError(f"Unknown status: {current}")


# if __name__ == "__main__":
#     yesterday = date.today() - timedelta(days=1)

#     print(is_overdue(None, TaskStatus.planned))  # False
#     print(is_overdue(yesterday, TaskStatus.done))  # False
#     print(is_overdue(yesterday, TaskStatus.in_progress))  # True

#     print(next_status(TaskStatus.planned))  # TaskStatus.in_progress
#     print(next_status(TaskStatus.in_progress))  # TaskStatus.done
#     print(next_status(TaskStatus.done))  # TaskStatus.done
#     print(next_status(TaskStatus.blocked))  # TaskStatus.blocked

# manualy wrapping
# def shout(func):
#     def wrappper():
#         print("Shouting...")
#         func()
#         print("Done shouting.")

#     return wrappper


# def greet():
#     print("Hello, world!")


# def shout(func):
#     def wrapper(*args, **kwargs):
#         print("Shouting...")
#         result = func(*args, **kwargs)
#         print("Done shouting.")
#         return result

#     return wrapper


# @shout
# def sum(a, b):
#     result = a + b
#     print(result)


# if __name__ == "__main__":
#     sum(3, 5)

#     # Output:
#     # Shouting...
#     # 8
#     # Done shouting.

project_names = ["Payments API", "Developer Portal", "Ops Console"]
slugs = [name.lower().replace(" ", "-") for name in project_names]
print(slugs)

tasks = [
    {"title": "ship docs", "done": False},
    {"title": "cut release", "done": True},
    {"title": "announce launch", "done": False},
]

open_titles = [task["title"] for task in tasks if not task["done"]]
print(open_titles)


def validate_project_names(name):
    if not name and not name.strip():
        raise ValueError("Project name cannot be blank.")
    if not isinstance(name, str):
        raise TypeError("Project name must be a string.")
    return name.strip()


print(validate_project_names("  Hassan Waheed Ali  "))
try:
    validate_project_names(1)
except Exception as e:
    print(e)


class Project:
    name: str
    slug: str
    archived: bool = False

    def __init__(self, name: str):
        self.name = validate_project_names(name)
        self.slug = self.name.lower().replace(" ", "-")


project = Project("  My Project  ")
print(project.name)  # Output: My Project
print(project.slug)  # Output: my-project
print(project.archived)  # Output: False

from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints, field_validator

# new way with Annotated and StringConstraints
stripped_name = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True, min_length=1, max_length=50
    ),  # this will automatically strip whitespace and validate that the name is not blank and has a max length of 50 characters
]


class ProjectCreate(BaseModel):
    name: stripped_name
    description: str | None = Field(default=None, max_length=200)

    # old way
    @field_validator("name")
    @classmethod
    def validate_name(cls, name: str) -> str:
        if not name.strip():
            raise ValueError("Project name cannot be blank.")
        return name.strip()


try:
    project = ProjectCreate(
        name="  My Project  ", description="This is a test project."
    )
    print(project.name)  # Output: My Project
    print(project.description)  # Output: This is a test project.

except Exception as e:
    print(e)
