from abc import ABC , abstractmethod

class Payment(ABC):

    def __init__(self,payment_id , amount):
        self.payment_id = payment_id
        self.amount = amount

    @abstractmethod
    def make_payment(self):
        pass

    def get_payment_details(self):
        return self.payment_id , self.amount

