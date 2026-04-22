s1 = {2,3,1}
s2 = {"b","a","c"}
s3 = list(zip(s1,s2))
print(s3)

list1 = [10,20,30,40]
list2 = [100,200,300,400]
for x,y in zip(list1,list2[::-1]):
    print(x,y)

stocks = ["a","b","c"]
price = [2175,1127,2750]
new_dict = {stocks: price for stocks, price in zip(stocks, price)}
print("\n{}".format(new_dict))