class Patient:
    def __init__(self, id, name, mobile, email):
        self.id = id
        self.name = name
        self.mobile = mobile
        self.email = email

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "mobile": self.mobile,
            "email": self.email
        }
