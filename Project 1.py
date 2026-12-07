shopper_name = "sam shore"

grocery_1_price = 2.50
grocery_2_price = 3.75
grocery_3_price = 1.99
grocery_4_price = 4.25
grocery_5_price = 2.00

grocery_1_quantity = 2
grocery_2_quantity = 3
grocery_3_quantity = 1
grocery_4_quantity = 2
grocery_5_quantity = 4

total_bill = (grocery_1_price * grocery_1_quantity) + \
             (grocery_2_price * grocery_2_quantity) + \
             (grocery_3_price * grocery_3_quantity) + \
             (grocery_4_price * grocery_4_quantity) + \
             (grocery_5_price * grocery_5_quantity)

total_items = grocery_1_quantity + grocery_2_quantity + \
              grocery_3_quantity + grocery_4_quantity + \
              grocery_5_quantity

average_price = total_bill / total_items

print(f"{shopper_name.title()}: Total bill ${total_bill:.2f}, average price per item ${average_price:.2f}")

shopper_name = "alex johnson"

grocery_1_price = 1.50
grocery_2_price = 5.25
grocery_3_price = 3.00
grocery_4_price = 2.75
grocery_5_price = 4.50

grocery_1_quantity = 5
grocery_2_quantity = 2
grocery_3_quantity = 3
grocery_4_quantity = 1
grocery_5_quantity = 2

total_bill = (grocery_1_price * grocery_1_quantity) + \
             (grocery_2_price * grocery_2_quantity) + \
             (grocery_3_price * grocery_3_quantity) + \
             (grocery_4_price * grocery_4_quantity) + \
             (grocery_5_price * grocery_5_quantity)

total_items = grocery_1_quantity + grocery_2_quantity + \
              grocery_3_quantity + grocery_4_quantity + \
              grocery_5_quantity

average_price = total_bill / total_items

print(f"{shopper_name.title()}: Total bill ${total_bill:.2f}, average price per item ${average_price:.2f}")