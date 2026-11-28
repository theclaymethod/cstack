"""A durable membership record is the authority for watched/unwatched state."""


class History:
    def __init__(self, store):
        self.store = store

    def watched(self, user, video):
        return (user, video) in self.store

    def mark(self, user, video):
        self.store.add((user, video))

    def unmark(self, user, video):
        self.store.discard((user, video))
