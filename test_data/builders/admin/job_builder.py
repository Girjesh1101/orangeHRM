class JobDataBuilder:

    def __init__(self):
        self.title = None
        self.description = None
        self.file = None
        self.note = None

    def with_title(self, title):
        self.title = title
        return self

    def with_description(self, description):
        self.description = description
        return self

    def with_note(self, note):
        self.note = note
        return self

    def with_file(self, file):
        self.file = file
        return self

    def build(self):
        return {
            "title": self.title,
            "description": self.description,
            "file": self.file,
            "note": self.note,
        }