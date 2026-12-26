class TransactionManager:

    def __init__(self):
        self.transactions = []

    def add_transaction(self, payment):
        self.transactions.append(payment)

    def process_payment(self, payment):
        payment_process = payment.make_payment()

        if "successful" in payment_process.lower():
            status = "Success"
        else:
            status = "Failed"

        payment.status = status

        self.add_transaction(payment)
        return payment_process

    def show_transactions(self):

        if not self.transactions:
            print("No transactions found")
            return

        for payment in self.transactions:
            print(f"Transaction ID: {payment.payment_id}")
            print(f"Amount: {payment.amount}")
            print(f"Status: {payment.status}")
            print("----------------------")


    def refund_payment(self,payment_id):
        for payment in self.transactions:
            if payment.payment_id == payment_id:

                if payment.status == "Success":
                    payment.status = "Refunded"
                    return "Refund Succesful"

                elif payment.status == "Refunded":
                    return "Already refunded"

                else :
                    return "Failed payment can't initiate refund"


        return "Transaction Not Found"
    

    def payment_report(self):
        total_transactions  = len(self.transactions)
        print(f"Total number of transactions is {total_transactions}")

        success_count = 0 

        for payment in self.transactions:

            if payment.status == "Success":
                success_count += 1 

        print(f"Total sucessful transaction is : {success_count}")



        failed_count = 0


        for payment in self.transactions :

            if payment.status == "Failed":
                failed_count += 1

        print(f"Total failed transaction is : {failed_count}")

        refund_count = 0 

        for payment in self.transactions :

            if payment.status == "Refunded":

                refund_count += 1

        print(f"Total number of refund count is : {refund_count}")


        total_amount = 0

        for payment in self.transactions:
            if payment.status == "Success":
                total_amount += payment.amount

        print(f"Total amount for transactions is {total_amount}")


    

