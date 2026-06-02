from storage.data import todos

class TodoService:

    @staticmethod
    def get_all_todos():
        return todos

    @staticmethod
    def get_todo_by_id(todo_id: int):

        for todo in todos:
            if todo.id == todo_id:
                return todo

        return {"message": "Todo not found"}

    @staticmethod
    def add_todo(todo):

        todos.append(todo)

        return {
            "message": "Todo added successfully",
            "todo": todo
        }

    @staticmethod
    def update_todo(todo_id: int, updated_todo):

        for index, todo in enumerate(todos):

            if todo.id == todo_id:

                todos[index] = updated_todo

                return {
                    "message": "Todo updated successfully",
                    "todo": updated_todo
                }

        return {"message": "Todo not found"}

    @staticmethod
    def delete_todo(todo_id: int):

        for todo in todos:

            if todo.id == todo_id:

                todos.remove(todo)

                return {
                    "message": "Todo deleted successfully"
                }

        return {"message": "Todo not found"}