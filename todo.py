class Todo:
    def __init__(self, id, content, status="未完了"):
        self.id = id
        self.content = content
        self.status = status

    def __str__(self):
        return f"ID: {self.id}, 内容: {self.content}, 状態: {self.status}"
