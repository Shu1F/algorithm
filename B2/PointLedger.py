class PointLedger:
    def __init__(self):
        self.user_dict = {}
        self.transfer_record = []

    def register(self, member_id, initial_points):
        if member_id in self.user_dict or 0 > initial_points:
            return False
        else:
            self.user_dict[member_id] = initial_points
            return True

    def balance(self, member_id):
        if member_id not in self.user_dict:
            return None
        else:
            return self.user_dict[member_id]

    def transfer(self, transfer_id, sender_id, receiver_id, amount):
        if sender_id not in self.user_dict or receiver_id not in self.user_dict or receiver_id == sender_id or 0 >= amount or transfer_id in self.transfer_record or amount > self.user_dict[sender_id]:
            return False
        else:
            self.user_dict[receiver_id] += amount
            self.user_dict[sender_id] -= amount
            self.transfer_record.append(transfer_id)
            return True

def main():
    ledger = PointLedger()
    assert ledger.register("a", 10) is True
    assert ledger.register("b", 0) is True
    assert ledger.register("a", 99) is False
    assert ledger.register("c", -1) is False
    assert ledger.balance("c") is None

    assert ledger.transfer("t1", "a", "b", 11) is False
    assert (ledger.balance("a"), ledger.balance("b")) == (10, 0)

    assert ledger.transfer("t1", "a", "b", 10) is True
    assert (ledger.balance("a"), ledger.balance("b")) == (0, 10)
    assert ledger.transfer("t1", "b", "a", 1) is False
    assert ledger.transfer("t2", "b", "b", 1) is False
    assert ledger.transfer("t3", "b", "c", 1) is False
    assert ledger.transfer("t4", "b", "a", 0) is False
    assert (ledger.balance("a"), ledger.balance("b")) == (0, 10)

    other = PointLedger()
    assert other.balance("a") is None
    assert other.register("a", 3) is True
    assert other.register("b", 0) is True
    assert other.transfer("t1", "a", "b", 1) is True
    assert (other.balance("a"), other.balance("b")) == (2, 1)
    assert (ledger.balance("a"), ledger.balance("b")) == (0, 10)
    print("すべてのテストに通りました")


if __name__ == "__main__":
    main()