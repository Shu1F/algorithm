class TicketBoard:
    def __init__(self):
        self.ticket_detail = {}

    def create(self, ticket_id):
        if ticket_id in self.ticket_detail:
            return False
        else:
            self.ticket_detail[ticket_id] = "open"
            return True
        
    def start(self, ticket_id):
        current_ticket = self.ticket_detail.get(ticket_id)
        if current_ticket == "open":
            self.ticket_detail[ticket_id] = "in_progress"
            return True
        else: return False

    def close(self, ticket_id):
        current_ticket = self.ticket_detail.get(ticket_id)
        if current_ticket == "in_progress":
            self.ticket_detail[ticket_id] = "closed"
            return True
        else: return False
        
    def reopen(self, ticket_id):
        current_ticket = self.ticket_detail.get(ticket_id)
        if current_ticket == "closed":
            self.ticket_detail[ticket_id] = "open"
            return True
        else: return False
        
    def status_of(self, ticket_id):
        return self.ticket_detail.get(ticket_id)