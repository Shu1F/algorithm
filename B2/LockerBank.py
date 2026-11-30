class LockerBank():
    def __init__(self, locker_num):
        self.locker_num = locker_num
        self.vacant_lockers = {}
        for locker in range(1, locker_num + 1):
            self.vacant_lockers[locker] = None

    def rent(self, user_id):
        for num, id in self.vacant_lockers.items():
            if user_id in self.vacant_lockers.values():
                return None
            elif id == None:
                self.vacant_lockers[num] = user_id
                return num
        return None
    
    def release(self, user_id):
        for num, id in self.vacant_lockers.items():
            if id == user_id:
                self.vacant_lockers[num] = None
                return True
        return False
    
    def locker_of(self, user_id):
        for num, id in self.vacant_lockers.items():
            if id == user_id:
                return num
        else:
            return None
        
    def available_count(self):
        vacant_count = 0
        for num, id in self.vacant_lockers.items():
            if id == None:
                vacant_count += 1
        return vacant_count
        
def main():
    bank = LockerBank(3)

    assert bank.rent("A") == 1, "最初の貸出は1番"
    assert bank.rent("A") is None, "同じ利用者への二重貸出は不可"
    assert bank.rent("B") == 2, "次の貸出は2番"
    assert bank.rent("C") == 3, "次の貸出は3番"
    assert bank.rent("D") is None, "満室ならNone"
    print("rent OK")

    assert bank.available_count() == 0, "満室なら空きは0"
    assert bank.release("D") is False, "借りていない利用者は返却不可"
    assert bank.release("B") is True
    assert bank.release("A") is True
    assert bank.locker_of("B") is None, "返却した利用者は未登録"
    assert bank.available_count() == 2
    assert bank.rent("D") == 1, "2番を先に返しても、空いている最小番号を選ぶ"

    other = LockerBank(1)
    assert other.locker_of("D") is None, "別のボードに貸出状況は引き継がれない"
    assert other.rent("D") == 1
    assert other.release("D") is True
    assert bank.locker_of("D") == 1, "別のボードで返却しても元の貸出は残る"

    print("全テストOK")


if __name__ == "__main__":
    main()