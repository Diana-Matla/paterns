class IdGenerator:
    def __init__(self):
        self.next = 0

    def next_id(self):
        value = self.next
        self.next += 1
        return value

