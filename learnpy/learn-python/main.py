# from datetime import date
# from enum import StrEnum, auto


def main():
    def sum(a: int, b: int) -> int:
        return a + b

    print(sum(5, 3))  # Output: 8

    dict_example: dict[str, str | int] = {
        "name": "Alice",
        "age": 30,
        "city": "New York",
    }
    print(dict_example)  # Output: {'name': 'Alice', 'age': 30, 'city': 'New York'}


#     def is_overdue(due_date, status):
#         if due_date is None:
#             return False
#         if status == "completed" or status == "done":
#             return False
#         return due_date < date.today()

#     def build_project(name: str, **kwargs):
#         project = {"name": name, "slug": slugify(name), "created_at": date.today()}
#         project.update(kwargs)
#         return project

#     def archeive_project(
#         name: str, version: str, notify: bool = True, force: bool = True
#     ) -> str:
#         if notify:
#             print(f"Archiving project {name} version {version}...")
#         if force:
#             print(f"Force archiving project {name} version {version}...")
#         return f"{name}_{version}.zip"

#     def slugify(text: str, separator: str = "-") -> str:
#         return text.lower().strip().replace(" ", separator)

#     print(slugify("   Hello World"))  # Output: hello-world
#     print(slugify("Hello World", "_"))  # Output: hello_world
#     print(
#         archeive_project("MyProject", "1.0", notify=False)
#     )  # Output: and returns "MyProject_1.0.zip"
#     print(
#         build_project("MyProject", description="A sample project")
#     )  # Output: {'name': 'MyProject', 'slug': 'myproject', 'description': 'A sample project'}

#     class Color(StrEnum):
#         RED = auto()
#         GREEN = auto()
#         BLUE = auto()

#     print(Color.RED)  # Output: Color.RED
#     print(f"Color: {Color.RED.value}")  # Output: Color: RED
#     if is_overdue(date(2024, 1, 1), "in progress"):
#         print(
#             f"The task is overdue.\n Due date: {date(2024, 1, 1)}\n Status: in progress\n Today's date: {date.today()}"
#         )
#     else:
#         print("The task is not overdue.")

#     # arrgs example realtime usage

#     # arrgs is a library that allows you to create command-line interfaces (CLIs) with ease. It provides a simple and intuitive way to define commands, arguments, and options for your CLI applications.

#     def sum(*args):
#         result = 0
#         for num in args:
#             result += num
#         return result

#     print(sum(1, 2, 3))  # Output: 6

#     def user_info(**kwargs):
#         for key, value in kwargs.items():
#             print(f"{key}: {value}")

#     user_info(name="Alice", age=30, city="New York")


if __name__ == "__main__":
    main()
