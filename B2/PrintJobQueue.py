from collections import deque

class PrintJobQueue:
    def __init__(self):
        self.print_jobs = {}
        self.priority_jobs = {}
        # pending_list = []
    
    def submit(self, job_id, pages):
        if not job_id or pages <= 0 or job_id in self.print_jobs or job_id in self.priority_jobs: 
            return False
        self.print_jobs[job_id] = pages
        return True
    
    def promote(self, job_id):
        if not job_id or job_id not in self.print_jobs or job_id in self.priority_jobs:
            return False
        self.priority_jobs[job_id] = self.print_jobs[job_id]
        self.print_jobs.pop(job_id)
        return True
    
    def cancel(self, job_id):
        if job_id in self.print_jobs:
            self.print_jobs.pop(job_id)
            return True
        elif job_id in self.priority_jobs:
            self.priority_jobs.pop(job_id)
            return True
        return False
    
    def print_next(self, max_pages):
        if (not self.priority_jobs and not self.print_jobs) or max_pages <= 0:
            return None
        
        if not(len(self.priority_jobs) <= 0):
            priority_key = next(iter(self.priority_jobs))
            if self.priority_jobs[priority_key] > max_pages:
                return None
            key = priority_key
            value = self.priority_jobs[priority_key]
            self.priority_jobs.pop(priority_key)
            return key, value
        
        elif not(len(self.print_jobs) <= 0):
            print_key = next(iter(self.print_jobs))
            if self.print_jobs[print_key] > max_pages:
                return None
            key = print_key
            value = self.print_jobs[print_key]
            self.print_jobs.pop(print_key)
            return key, value
        
        return None
    
    def pending(self):
        pending_list = []
        for priority_id, priority_page in self.priority_jobs.items():
            pending_list.append((priority_id, priority_page))
        for print_id, print_page in self.print_jobs.items():
            pending_list.append((print_id, print_page))
        return pending_list
    

def main():
    queue = PrintJobQueue()

    assert queue.submit("a", 6) is True
    assert queue.submit("b", 2) is True
    assert queue.submit("c", 4) is True
    assert queue.submit("d", 1) is True
    assert queue.submit("b", 9) is False

    assert queue.promote("c") is True
    assert queue.promote("d") is True
    assert queue.pending() == [("c", 4), ("d", 1), ("a", 6), ("b", 2)]

    assert queue.print_next(3) is None
    assert queue.cancel("a") is True
    assert queue.print_next(4) == ("c", 4)
    assert queue.submit("c", 3) is True

    snapshot = queue.pending()
    snapshot.clear()
    assert queue.pending() == [("d", 1), ("b", 2), ("c", 3)]

    other = PrintJobQueue()
    assert other.pending() == []
    assert other.submit("b", 7) is True
    assert queue.pending() == [("d", 1), ("b", 2), ("c", 3)]

    print("公開テスト通過")


if __name__ == "__main__":
    main()