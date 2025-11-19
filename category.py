from Product import getProduct

def Category():
    listProduct = getProduct()
    return listProduct

listProduct = Category()
print(listProduct)
