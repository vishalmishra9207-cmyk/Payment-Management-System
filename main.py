
from upi_payments import UPIPayment
from card_payment import CardPayment
from transaction import TransactionManager

manager = TransactionManager()

upi_pay = UPIPayment("TXN101", 500, "vishal@upi")
card_pay = CardPayment("TXN201", 1000, "1234567890123456")

print(manager.process_payment(upi_pay))
print(manager.process_payment(card_pay))

print("\n----- Transaction History -----")
manager.show_transactions()

print(manager.refund_payment("TXN101"))
manager.show_transactions()

print(manager.refund_payment("TXN101"))
manager.show_transactions()


print(manager.refund_payment("TXN101"))

manager.payment_report()