from upi_payments import UPIPayment
from card_payment import CardPayment


pay = UPIPayment("TXN101",500,"vishal@upi")

print(pay.make_payment())


payment_details = pay.get_payment_details()

print(f"Transaction id : {payment_details[0]} ")
print(f"Transaction amount : {payment_details[1]} ")


card_pay = CardPayment("TXN201", 500, "1234567890123456")

print(card_pay.make_payment())
