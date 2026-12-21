from uuid import uuid4

from app.core.errors import Conflict, NotFound


class Requests:
    def __init__(self):
        self.items: dict[str, dict] = {}

    def create(self, action: str, course_code: str) -> dict:
        rid = uuid4().hex
        self.items[rid] = {"id": rid, "action": action, "course_code": course_code, "status": "draft"}
        return self.items[rid]

    def confirm(self, rid: str) -> dict:
        item = self.items.get(rid)
        if not item:
            raise NotFound("Request not found")
        if item["status"] != "draft":
            raise Conflict("Request already confirmed")
        item["status"] = "confirmed"
        return item
