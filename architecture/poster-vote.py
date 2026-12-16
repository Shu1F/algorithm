class PosterVote:
    def __init__(self, poster_ids):
        self.poster_ids = []
        for id in poster_ids:
            self.poster_ids.append(id)
        self.vote_managements = {}
        self.vote_counts = {}
        for id in self.poster_ids:
            self.vote_counts[id] = 0

    def vote(self, visitor_id, poster_id):
        if poster_id not in self.vote_counts: return False

        if visitor_id in self.vote_managements:
            past_poster_id = self.vote_managements.get(visitor_id)
            if past_poster_id == poster_id:
                return False
            elif past_poster_id == None:
                self.vote_managements[visitor_id] = poster_id
                self.vote_counts[poster_id] += 1
                return True                
            else:
                self.vote_managements[visitor_id] = poster_id
                self.vote_counts[poster_id] += 1
                self.vote_counts[past_poster_id] -= 1
                return True

        self.vote_managements[visitor_id] = poster_id
        self.vote_counts[poster_id] += 1
        return True

    def withdraw(self, visitor_id):
        if visitor_id not in self.vote_managements or self.vote_managements.get(visitor_id) == None: return False
        poster_id = self.vote_managements.get(visitor_id, "")
        if poster_id == "": return False
        self.vote_managements[visitor_id] = None
        self.vote_counts[poster_id] -= 1
        return True

    def counts(self):
        return self.vote_counts.copy()
        