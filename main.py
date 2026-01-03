number_of_products = int(input("Enter number of products: "))

max_sales = 0
best_selling_product = "None"

for i in range(number_of_products):
    product_name = input("Enter product name: ")
    product_sales = int(input("Enter product sales: "))

    if product_sales > max_sales:
        max_sales = product_sales
        best_selling_product = product_name
        print("New Best-Selling Product Identified")
    else:
        print("Product is not the best seller")

print("Best-Selling Product is:", best_selling_product)
