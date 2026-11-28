"""Small synthetic media library. Only the current selection may be displayed."""


class Library:
    def __init__(self, fetch):
        self.fetch = fetch
        self.selected = None
        self.loading = False
        self.data = None
        self.error = None
        self.theme = "light"

    def select(self, item):
        self.selected = item
        self.loading = True
        self.error = None
        self.fetch(item, self.loaded, self.failed)

    def loaded(self, data):
        self.data = data
        self.loading = False

    def failed(self, error):
        self.error = error
        self.loading = False

    def clear(self):
        self.selected = None
        self.data = None
        self.error = None
        self.loading = False

    def set_theme(self, theme):
        self.theme = theme
