from payment import Payment 

class UPIPayment(Payment):

    def __init__(self, payment_id, amount,upi_id):
        super().__init__(payment_id, amount)
        self.upi_id = upi_id


    def make_payment(self):

        if "@" in self.upi_id:
            return f"Payment successfull via {self.upi_id}"
        else :
            return "Invalid UPI ID"


