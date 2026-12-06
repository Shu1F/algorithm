class MatchScorebook:
    def __init__(self):
        self.matches = {}
        self.goals = {}

    def schedule(self, match_id, home, away):
        if match_id in self.matches or home == away:
            return False

        self.matches[match_id] = []
        self.matches[match_id].append((home, away))
        return True
    
    def record_result(self, match_id, home_goals, away_goals):
        if match_id not in self.matches or match_id in self.goals or home_goals < 0 or away_goals < 0:
            return False
        
        self.goals[match_id] = []
        self.goals[match_id].append((home_goals, away_goals))
        return True   

    def reopen(self, match_id):
        if match_id not in self.matches or match_id not in self.goals:
            return False

        self.goals[match_id].pop(match_id)
        return True
    
    def team_summary(self, team):
        # if team not in self.matches: return False

        matches_count = 0
        wins_count = 0
        draws_count = 0
        losses_count = 0
        match_list = []

        for id, match in self.matches.items():
            for home, away in match:
                if team not in (home, away):
                    continue
                if id in self.goals:
                    matches_count += 1
                    match_list.append(id)

        for id in match_list:
            if id not in self.goals:
                continue
            for home, away in self.matches[id]:
                if home == team:
                    home_goal, away_goal = self.goals[id]
                    if home_goal == away_goal:
                        draws_count += 1
                    elif home_goal > away_goal:
                        wins_count += 1
                    elif away_goal > home_goal:
                        losses_count += 1

                elif away == team:
                    home_goal, away_goal = self.goals[id]
                    if home_goal == away_goal:
                        draws_count += 1
                    elif home_goal > away_goal:
                        losses_count += 1
                    elif away_goal > home_goal:
                        wins_count += 1

        return matches_count, wins_count, draws_count, losses_count
    
def main():
    book = MatchScorebook()

    assert book.schedule("m1", "Red", "Blue") is True
    assert book.schedule("m1", "Red", "Green") is False
    print(book.team_summary("Red"))
    assert book.team_summary("Red") == (0, 0, 0, 0)

    assert book.record_result("m1", -1, 0) is False
    assert book.record_result("m1", 2, 0) is True
    assert book.record_result("m1", 0, 3) is False
    print(book.team_summary("Red"))
    assert book.team_summary("Red") == (1, 1, 0, 0)
    assert book.team_summary("Blue") == (1, 0, 0, 1)

    assert book.schedule("m2", "Blue", "Red") is True
    assert book.record_result("m2", 1, 1) is True
    assert book.team_summary("Red") == (2, 1, 1, 0)

    assert book.reopen("m1") is True
    assert book.reopen("m1") is False
    assert book.team_summary("Red") == (1, 0, 1, 0)
    assert book.record_result("m1", 0, 1) is True
    assert book.team_summary("Red") == (2, 0, 1, 1)

    assert MatchScorebook().team_summary("Red") == (0, 0, 0, 0)


if __name__ == "__main__":
    main()