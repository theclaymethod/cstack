"""Registration authority. A verified account requires an invitation."""


class Registration:
    def __init__(self):
        self.sent_at = None
        self.verified_at = None

    def invite(self, now):
        if self.verified_at is not None:
            return False
        self.sent_at = now
        return True

    def verify(self, now):
        if self.sent_at is None or self.verified_at is not None:
            return False
        self.verified_at = now
        return True
