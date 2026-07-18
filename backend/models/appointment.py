class Appointment:
    def __init__(self, id, patient_id, doctor_id, date, problem, status):
        self.id = id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date
        self.problem = problem
        self.status = status

    def to_dict(self):
        return {
            "id": self.id,
            "patient_id": self.patient_id,
            "doctor_id": self.doctor_id,
            "date": self.date,
            "problem": self.problem,
            "status": self.status
        }
