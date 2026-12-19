
from payment import Payment

class CardPayment(Payment):

    def __init__(self, payment_id, amount, card_number):
        super().__init__(payment_id, amount)
        self.card_number = card_number

    def make_payment(self):
        if len(self.card_number) == 16 and self.card_number.isdigit():
            return "Payment Successful via Card !!"
        else:
            return "Invalid Card Number. Transaction Failed !!"
