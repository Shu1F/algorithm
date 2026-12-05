from enum import Enum

class InspectionStatus(Enum):
    PENDING = "pending"
    COMPLETE = "complete"


class DeviceInspectionBoard:
    def __init__(self):
        self.device_inspections = {}
        self.status = {}

    def register(self, inspection_id, label):
        if inspection_id in self.device_inspections: 
            return False
        self.device_inspections[inspection_id] = label
        self.status[inspection_id] = InspectionStatus.PENDING
        return True

    def complete_many(self, ids):
        if not ids or len(ids) != len(set(ids)): 
            return False

        for id in ids:
            if (
                id not in self.device_inspections
                or self.status.get(id) == InspectionStatus.COMPLETE
            ):
                return False
        for id in ids:
            self.status[id] = InspectionStatus.COMPLETE

        return True

    def reopen(self, inspection_id):
        self.status[inspection_id] = InspectionStatus.PENDING
        return True

    def remove(self, inspection_id):
        if (
            inspection_id not in self.device_inspections
            or self.status.get(inspection_id) == InspectionStatus.PENDING
        ):
            return False
        self.device_inspections.pop(inspection_id)
        self.status.pop(inspection_id)
        return True

    def pending(self):
        pending_list = []
        for id, label in self.device_inspections.items():
            if self.status[id] == InspectionStatus.PENDING:
                pending_list.append((id, label))
        return pending_list




def main():
    board = DeviceInspectionBoard()
    assert board.register("a", "温度計") is True
    assert board.register("b", "圧力計") is True
    assert board.register("c", "流量計") is True
    assert board.register("a", "交換品") is False
    print("Register OK")

    original = [("a", "温度計"), ("b", "圧力計"), ("c", "流量計")]
    assert board.complete_many(["a", "missing"]) is False
    assert board.complete_many(["b", "b"]) is False
    assert board.complete_many([]) is False
    print("Complete OK")
    assert board.pending() == original

    assert board.complete_many(["b", "a"]) is True
    assert board.complete_many(["c", "a"]) is False
    assert board.register("a", "交換品") is False
    assert board.pending() == [("c", "流量計")]

    assert board.reopen("a") is True
    assert board.remove("a") is False
    assert board.remove("b") is True
    assert board.register("b", "再点検") is True

    expected = [("a", "温度計"), ("c", "流量計"), ("b", "再点検")]
    assert board.pending() == expected
    snapshot = board.pending()
    snapshot.clear()
    assert board.pending() == expected

    other = DeviceInspectionBoard()
    assert other.pending() == []
    assert other.register("a", "別の機器") is True
    assert other.pending() == [("a", "別の機器")]
    assert board.pending() == expected
    print("OK")


if __name__ == "__main__":
    main()