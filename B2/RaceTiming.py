from enum import Enum

class playerStatus:
    DISSQUALIFICATION = "disqualification"
    QUALIFICATION = "qualification"

class RaceTiming:
    def __init__(self):
        self.players = []
        self.status = {}
        self.times = {}

    def register(self, runner_id):
        if runner_id == "" or runner_id in self.players: return False

        self.players.append(runner_id)
        self.status[runner_id] = playerStatus.QUALIFICATION
        return True
    
    def start(self, runner_id, time):
        if (
            runner_id not in self.players
            or time < 0
            or self.status[runner_id] == playerStatus.DISSQUALIFICATION
            or runner_id in self.times
        ):
            return False
        
        # if len(self.times[runner_id]) > 0: return False

        self.times[runner_id] = []
        self.times[runner_id].append(time)
        return True
    
    def finish(self, runner_id, time):
        if (
            time <= 0
            or runner_id not in self.players
            or runner_id not in self.players
            or self.status[runner_id] == playerStatus.DISSQUALIFICATION
            or runner_id not in self.times
        ):
            return False
        
        if len(self.times[runner_id]) > 1 or len(self.times[runner_id]) < 1:
            return False
        self.times[runner_id].append(time)
        return True
    
    def disqualify(self, runner_id):
        if runner_id not in self.players or self.status[runner_id] == playerStatus.DISSQUALIFICATION:
            return False
        self.status[runner_id] = playerStatus.DISSQUALIFICATION
        return True
    
    def ranking(self):
        ranking_dict = {}
        result_list = []

        for id, time in self.times.items():
            if len(time) < 2 or self.status[id] == playerStatus.DISSQUALIFICATION:
                continue
            else: ranking_dict[id] = time[1] - time[0]

        sorted_ranking = dict(sorted(ranking_dict.items(), key = lambda x : (x[1], x[0])))

        for id, time in sorted_ranking.items():
            result_list.append((id, time))

        return result_list





def main():
    race = RaceTiming()

    # 未登録の選手と無効なID
    assert race.register("") is False
    assert race.start("unknown", 0) is False
    assert race.finish("unknown", 1) is False
    assert race.disqualify("unknown") is False
    # print(race.ranking())
    assert race.ranking() == []

    # 開始・終了の境界と、拒否後の記録
    assert race.register("b") is True
    assert race.finish("b", 10) is False
    assert race.start("b", -1) is False
    # print(race.start("b", 0))
    # print(race.ranking())
    assert race.start("b", 0) is True
    assert race.register("b") is False
    assert race.start("b", 2) is False
    assert race.finish("b", 0) is False
    # print(race.ranking())   
    # print(race.ranking())
    assert race.ranking() == []
    assert race.finish("b", 10) is True
    assert race.finish("b", 11) is False
    assert race.start("b", 12) is False
    # print(race.ranking())
    assert race.ranking() == [("b", 10)]

    # 経過時間で並べ、同タイムならID順
    assert race.register("a") is True
    assert race.start("a", 3) is True
    assert race.finish("a", 13) is True
    assert race.register("c") is True
    assert race.start("c", 12) is True
    assert race.finish("c", 20) is True
    # print(race.ranking())
    assert race.ranking() == [("c", 8), ("a", 10), ("b", 10)]

    # スタート前・走行中・完走後の失格
    assert race.register("d") is True
    # print(race.disqualify("d"))
    assert race.disqualify("d") is True
    assert race.start("d", 0) is False
    assert race.register("d") is False

    assert race.register("e") is True
    assert race.start("e", 0) is True
    assert race.disqualify("e") is True
    assert race.finish("e", 1) is False

    assert race.disqualify("b") is True
    assert race.disqualify("b") is False
    print(race.ranking())
    assert race.ranking() == [("c", 8), ("a", 10)]

    # 取得結果と別インスタンスの独立性
    snapshot = race.ranking()
    snapshot.clear()
    assert race.ranking() == [("c", 8), ("a", 10)]

    other = RaceTiming()
    assert other.ranking() == []
    assert other.register("a") is True


if __name__ == "__main__":
    main()