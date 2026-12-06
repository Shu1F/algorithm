class VendingMachine:
    def __init__(self):
        self.prices = {}
        self.quantities = {}
        self.balance = 0

    def add_stock(self, code, price, quantity):
        if code == "" or price <= 0 or quantity <= 0:
            return False
        if code in self.prices and price != self.prices[code]:
            return False
        if code not in self.prices:
            self.quantities[code] = quantity
            self.prices[code] = price
        else:
            self.prices[code] = price
            self.quantities[code] += quantity
        return True
    
    def insert(self, amount):
        if amount <= 0: return False
        self.balance += amount
        return True
    
    def buy(self, code):
        if (
            code not in self.prices
            or self.quantities[code] == 0 
            or self.balance < self.prices[code]
        ):
            return False
        self.quantities[code] -= 1
        self.balance -= self.prices[code]
        return True
    
    def refund(self):
        if self.balance == 0:
            return 0
        refund_money = self.balance
        self.balance = 0

        return refund_money
    
    def status(self, code):
        if code not in self.prices:
            return None
        return (self.prices[code], self.quantities[code])


    
def main():
    machine = VendingMachine()

    assert machine.add_stock("tea", 120, 1) is True
    assert machine.add_stock("tea", 120, 1) is True
    assert machine.add_stock("tea", 130, 5) is False
    assert machine.status("tea") == (120, 2)

    assert machine.insert(100) is True
    assert machine.buy("tea") is False
    assert machine.status("tea") == (120, 2)

    assert machine.insert(150) is True
    assert machine.buy("tea") is True
    assert machine.buy("tea") is True
    assert machine.status("tea") == (120, 0)

    assert machine.insert(200) is True
    assert machine.buy("tea") is False
    assert machine.refund() == 210
    assert machine.refund() == 0

    assert machine.add_stock("tea", 120, 1) is True
    assert machine.status("tea") == (120, 1)
    assert VendingMachine().status("tea") is None

    print("all ok")


if __name__ == "__main__":
    main()