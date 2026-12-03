class PlaylistLibrary:
    def __init__(self):
        self.play_list_dict = {}

    def create(self, name):
        if name in self.play_list_dict:
            return False
        self.play_list_dict[name] = []
        return True
    
    def add_track(self, name, track_id):
        if name not in self.play_list_dict or track_id in self.play_list_dict[name]:
            return False
        self.play_list_dict[name].append(track_id)
        return True
        
    def rename(self, old, new):
        if old not in self.play_list_dict or new in self.play_list_dict:
            return False
        self.play_list_dict[new] = self.play_list_dict.pop(old)
        return True
        
    def copy_playlist(self, source, target):
        if source not in self.play_list_dict or target in self.play_list_dict:
            return False
        self.play_list_dict[target] = []
        for i in range(len(self.play_list_dict[source])):
            self.play_list_dict[target].append(self.play_list_dict[source][i])
        return True
        
    def tracks(self, name):
        if name not in self.play_list_dict:
            return None
        return self.play_list_dict[name]



def main():
    library = PlaylistLibrary()
    assert library.create("work") is True
    assert library.create("work") is False
    assert library.add_track("work", "t2") is True
    assert library.add_track("work", "t1") is True
    assert library.add_track("work", "t2") is False

    assert library.copy_playlist("work", "backup") is True
    assert library.rename("work", "backup") is False
    assert library.rename("work", "focus") is True
    assert library.tracks("work") is None
    assert library.add_track("focus", "t3") is True
    assert library.tracks("backup") == ["t2", "t1"]

    snapshot = library.tracks("focus")
    snapshot.clear()
    assert library.tracks("focus") == ["t2", "t1", "t3"]
    assert PlaylistLibrary().tracks("focus") is None
    print("OK")


if __name__ == "__main__":
    main()