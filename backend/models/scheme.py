class Scheme:
    def __init__(self, id, scheme_name, eligibility, benefits, documents):
        self.id = id
        self.scheme_name = scheme_name
        self.eligibility = eligibility
        self.benefits = benefits
        self.documents = documents

    def to_dict(self):
        return {
            "id": self.id,
            "scheme_name": self.scheme_name,
            "eligibility": self.eligibility,
            "benefits": self.benefits,
            "documents": self.documents
        }
