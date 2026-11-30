#Sales as a class, invoice dict.
import os
f = open ("salessummary.txt", "x") #makes the summary.

class Sale:
   def __init__(self, invoice, salesperson, make, model, year, price):
       self.invoice = invoice
       self.salesperson = salesperson
       self.make = make
       self.model = model
       self.year = year
       self.price = price

chosen_invoice_number = int(input("Enter the invoice number: "))
with open("AutoSales.txt") as f:
    print(f.readline(chosen_invoice_number))
