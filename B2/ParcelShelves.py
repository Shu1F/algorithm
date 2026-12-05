class ParcelShelves:
    def __init__(self):
        self.shelf_capacities = {}
        self.shelf_store = {}

    def add_shelf(self, shelf_id, capacity):
        if not shelf_id or shelf_id in self.shelf_capacities or capacity <= 0:
            return False
        self.shelf_capacities[shelf_id] = capacity
        self.shelf_store[shelf_id] = []
        return True
    
    def store(self, parcel_id, shelf_id):
        if not parcel_id or shelf_id not in self.shelf_capacities:
            return False
        
        for value_list in self.shelf_store.values():
            if parcel_id in value_list:
                return False

        if len(self.shelf_store[shelf_id]) >= self.shelf_capacities[shelf_id]:
            return False
        
        self.shelf_store[shelf_id].append(parcel_id)
        return True
    
    def move(self, parcel_id, target_shelf_id):
        if (
            target_shelf_id not in self.shelf_store
            or target_shelf_id not in self.shelf_capacities
        ):
            return False

        origin_key = None
        for key, value_list in self.shelf_store.items():
            if parcel_id in value_list:
                origin_key = key
                break

        if origin_key is None or origin_key == target_shelf_id:
            return False

        if len(self.shelf_store[target_shelf_id]) >= self.shelf_capacities[target_shelf_id]:
            return False

        self.shelf_store[origin_key].remove(parcel_id)
        self.shelf_store[target_shelf_id].append(parcel_id)
        return True
    
    def remove(self, parcel_id):
        for value_list in self.shelf_store.values():
            if parcel_id in value_list:
                value_list.remove(parcel_id)
                return True
        return False
        
    def parcels_on(self, shelf_id):
        if shelf_id not in self.shelf_store:
            return None
        
        return list(self.shelf_store[shelf_id])
        


    
def main():
    shelves = ParcelShelves()

    assert shelves.add_shelf("A", 2) is True
    assert shelves.add_shelf("B", 2) is True

    assert shelves.store("p1", "A") is True
    assert shelves.store("p2", "A") is True
    assert shelves.store("p3", "B") is True
    assert shelves.store("p4", "B") is True

    assert shelves.move("p1", "B") is False
    assert shelves.parcels_on("A") == ["p1", "p2"]
    assert shelves.parcels_on("B") == ["p3", "p4"]

    assert shelves.remove("p3") is True
    assert shelves.move("p1", "B") is True
    assert shelves.parcels_on("A") == ["p2"]
    assert shelves.parcels_on("B") == ["p4", "p1"]

    assert shelves.store("p1", "A") is False
    assert shelves.store("p3", "A") is True

    snapshot = shelves.parcels_on("A")
    snapshot.clear()
    assert shelves.parcels_on("A") == ["p2", "p3"]
    assert shelves.parcels_on("unknown") is None

    print("公開テスト通過")


if __name__ == "__main__":
    main()