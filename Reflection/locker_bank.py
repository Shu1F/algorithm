class LockerBank():
    def __init__(self, locker_num):
        self.locker_num = locker_num
        self.reservations = {}
        for num in range(1, locker_num + 1):
            self.reservations[num] = None
        
    def rent(self, user_id):
        for num, id in self.reservations.items():
            if user_id in self.reservations.values():
                return None
            elif id == None:
                self.reservations[num] = user_id
                return num
        return None

    def release(self, user_id):
        for num, id in self.reservations.items():
            if id == user_id:
                self.reservations[num] = None
                return True
        return False

    def locker_of(self, user_id):
        for num, id in self.reservations.items():
            if id == user_id: return num
        return None       

    def available_count(self):
        vacant_count = 0
        for num, id in self.reservations.items():
            if id == None:
                self.reservations[num] = None
                vacant_count += 1
        return vacant_count
    
def main():
    bank = LockerBank(2)
    print("test開始")

    assert bank.available_count() == 2
    assert bank.locker_of("A") is None
    assert bank.release("A") is False
    assert bank.available_count() == 2

    assert bank.rent("A") == 1
    assert bank.rent("A") is None
    assert bank.locker_of("A") == 1
    assert bank.available_count() == 1

    assert bank.rent("B") == 2
    assert bank.rent("C") is None
    assert bank.locker_of("C") is None
    assert bank.available_count() == 0

    assert bank.release("A") is True
    assert bank.locker_of("A") is None
    assert bank.available_count() == 1
    assert bank.rent("C") == 1

    other = LockerBank(2)
    assert other.available_count() == 2
    assert other.locker_of("B") is None
    assert other.rent("B") == 1
    assert bank.locker_of("B") == 2
    assert bank.available_count() == 0

    print("すべてのテストに通過しました")

if __name__ == "__main__":
    main()