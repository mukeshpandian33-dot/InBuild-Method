import csv 
import pandas as pd 
from tabulate import tabulate
from datetime import date

#This function is used for reading the product file
def product_read():
    with open("product.csv","r") as pro:
          rows1=list(csv.reader(pro))
    return(rows1)


#This function is used for reading the user file
def user_list():
    with open("user.csv","r") as pro:
               rows1=list(csv.reader(pro))
    return(rows1)


# This function is used for reading the product file
def add_to_cart_read():
    with open("addtocart.csv","r") as pro:
               rows1=list(csv.reader(pro))
    return(rows1)

# This function is used for reading the wishlist file
def wish_list_read():
    with open("wishlist.csv","r+") as add:
                 rows=list(csv.reader(add))
    return(rows)

# This function is used for reading the buyer order file 
def buyerorder_read():
    with open("buyerorder.csv","r+") as add:
            rows=list(csv.reader(add))
    return(rows)


# This function is used for reading the order mapping file
def order_product():
    with open("order_product_mapping.csv","r") as order:
                rows=list(csv.reader(order))
    return(rows)

# This function is used for creating an account
def create_account():
                with open("user.csv","r") as user:
                     read=list(csv.DictReader(user))
                Email=input("Enter your email ID:")
                for i in read:
                     if i["Email"]==Email:
                          print("This gmail address already exists.....")
                          create_account()
                print("Your password must be of 8 characters.....")
                i=True
                while i:
                    password=input("Enter your password:")
                    if len(password)>=8:
                            i=False
                    else :
                            print("Your password must be of 8 characters.....")
                role=input("Enter your role (seller or buyer)")
                address=input("Enter your address:")
                i=True
                while i:
                    number=input("Enter your phone number:")
                    if len(number)==10:
                         i=False
                    else :
                         print("Your mobile number must be of 10 digits.....")
                Name=input("Enter your name:")
                a=[]
                with open("user.csv","r+",newline="") as user:
                    rows=list(csv.reader(user))
                if len(rows)==1:
                    new_id=1
                else:
                    last_id=int(rows[-1][0])
                    new_id=last_id+1
                with open("user.csv","a",newline="") as file:
                    writer=csv.writer(file)
                    writer.writerow([new_id,Name,Email,password,number,address,role])
                    me=[new_id,Name,Email,password,number,address,role]
                    print("            ")
                    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                    print("         Your registration was successful.")
                    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                    print("            ")
                openpage()




# This function is used for customers to order
def order(a,b,me):
    while True:
        items=int(input("Enter the number of items you want:"))
        if int(items)<=int(b[3]) and int(b[3])>=0 and int(items)>=0:
            break
    print("1) conform this order\n2) back\n3) Exit")
    while True:
        conformation=input("Choose and enter an option from the above list:")
        if conformation in ["1","2","3"]:
             break
        else:
             print("Enter the correct value....")
    if conformation=="1":
        if int(b[3])==0:
             print("There is no stock available..")
             added_list(a,b,me)
        elif items<int(b[3]):         
            print("Pay to this gpay number:",b[6])
            print("          ")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            print("     Your order has been successfully registered.")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            print("          ")
            with open("product.csv","r+") as seller:
                rows=list(csv.reader(seller))
            for i in rows:
                if i[0]==b[0]:
                    i[3]=int(i[3])
                    i[3]-=items
            
            with open("product.csv","w") as seller:
                writer=csv.writer(seller)
                writer.writerows(rows)
            current_date = date.today()
            row_order=buyerorder_read()
            if len(row_order)==1:
                new_id=1
            else:
                last_id=int(row_order[-1][0])
                new_id=last_id+1
            with open("buyerorder.csv","a",newline="") as user:
                        writer=csv.writer(user)
                        writer.writerows([[new_id,me[0],current_date,b[5]]])
            row_order_map=order_product()
            if len(row_order_map)==1:
                new1_id=1
            else:
                last1_id=int(row_order_map[-1][0])
                new1_id=last1_id+1
            with open("order_product_mapping.csv","a+",newline="") as user:
                writer=csv.writer(user)
                writer.writerows([[new1_id,new_id,b[0],items,items*int(b[5])]])
            view_product(me)

        else:
            order(b,me)
    elif conformation=="2":
        added_list(a,b,me)
    elif conformation=="3":
        return()



    
# This function is used for the customer to add in the cart.
def addtocart(a,row,me):
    quantity=int(input("Enter the number of items you want to add to the cart:"))
    if int(row[3])==0:
            print(" ")
            print("There is no stock available....")
            print(" ")
            view_product(me)
    elif quantity<=int(row[3]):
        rows_product=add_to_cart_read()
        if len(rows_product)==1:
            new_id=1
        else:
            last_id=int(rows_product[-1][0])
            new_id=last_id+1
        with open("addtocart.csv","a",newline="") as add:
                writer=csv.writer(add)
                writer.writerow([new_id,me[0],row[0],int(row[5])*quantity,quantity])
                print("            ")
                print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                print("   Your product is added to the cart successfully.")
                print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                print("            ")
        view_product(me)
    else:
      print("Enter the correct quantity...")
      addtocart(a,row,me)




# This is for adding a product to the wishlist.
def addtowish(a,row,me):
        rows=wish_list_read()
        if len(rows)==1:
                    new_id=1
        else:
            last_id=int(rows[-1][0])
            new_id=last_id+1
        with open("wishlist.csv","a",newline="") as add:
            writer=csv.writer(add)
            writer.writerow([new_id,me[0],row[0]])
        print("            ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("       Product added to wishlist successfully..")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("            ")
        view_product(me)
     

     

# This is used when a buyer adds a product to their cart, wishlist, or order.
def added_list(a,row,me):
    print("1) Add to cart\n2) Add to wish list\n3) Order\n4) Back")
    test=["1","2","3","4"]
    while True:
        num=input("Choose and enter an option from the above list:")
        if num in test:
            break
        else:
             print("Enter the valid option .....")
    if num=="1":
        addtocart(a,row,me)
    elif num=="2":
        addtowish(a,row,me)
    elif num=="3":
        order(a,row,me)
    elif num=="4":
        view_product(me)



# This is for the customer to view a product.
def view_product(me):
                print("============================================ Welcome to product list ===============================================")
                rows=product_read()
                sample_list=[]
                choise_list=[]
                serial=1
                print("===============================================================================")
                print("                    ","category of the product")
                print("================================================================================")
                for i in rows:
                    if i[1] not in sample_list and i[1]!="category of the product":
                        print(str(serial)+")",i[1])
                        choise_list.append(i[1])
                        serial+=1
                    sample_list.append(i[1])
                print("5) Exit")
                print("6) Main page")
                test=["1","2","3","4","5","6"]
                while True:
                    type_of=input("Choose and enter an option from the above list:")
                    if type_of in test:
                        break
                    else:
                         print("Enter valid option")
                if type_of=="1":
                    serial=1
                    select1=[]
                    lis2=[]
                    for i in rows:
                        if choise_list[0]==i[1]:
                            select1.append([serial,"|",i[2],"|",i[5],"|",i[3],"pieces only available"])
                            lis2.append([serial,i[2],i[5],i[3]+ " pieces only available"])
                            serial+=1
                    head=["ProductId","Productname","Cost","Available product"]
                    print(tabulate(lis2,headers=head,tablefmt='fancy_grid'))
                    while True:
                        select=input("Enter the product id:")
                        if select.isdigit()==True:
                            if (int(select)-1)<=serial:
                                break
                        else:
                             print("Enter the valid option")
                    select_value=select1[int(select)-1]
                    print(" ")
                    print("===================================================================================================================")
                    print("                      ",*select_value)
                    print("===================================================================================================================")
                    print(" ")
                    for i in rows:
                            if str(select1[int(select)-1][2])==i[2]:
                                row=i
                    added_list(select_value,row,me)
                elif type_of=="2":
                    serial=1
                    select1=[]
                    lis3=[]
                    for i in rows:
                        if choise_list[1]==i[1]:
                            select1.append([serial,"|",i[2],"|",i[5],"|",i[3],"pieces only available"])
                            lis3.append([serial,i[2],i[5],i[3]+ " pieces only available"])
                            serial+=1
                    head=["ProductId","Productname","Cost","Available product"]
                    print(tabulate(lis3,headers=head,tablefmt='fancy_grid'))
                    select=int(input("Enter the product id:"))
                    print(select1[select-1][2])
                    for i in rows:
                        if select1[select-1][2]==i[2]:
                            row=i
                    select_value=select1[select-1]
                    print(" ")
                    print("===================================================================================================================")
                    print("                            ",*select_value)
                    print("===================================================================================================================")
                    print(" ")
                    added_list(select_value,row,me)
                elif type_of=="3":
                    serial=1
                    select1=[]
                    lis4=[]
                    for i in rows:
                        if choise_list[2]==i[1]:
                            select1.append([serial,"|",i[2],"|",i[5],"|",i[3],"pieces only available"])
                            lis4.append([serial,i[2],i[5],i[3]+ " pieces only available"])
                            serial+=1
                    head=["ProductId","Productname","Cost","Available product"]
                    print(tabulate(lis4,headers=head,tablefmt='fancy_grid'))
                    select=int(input("Enter the serial number:"))
                    a=select1[select-1]
                    for i in rows:
                            if select1[select-1][2]==i[2]:
                                row=i
                    print("      ")
                    print("===================================================================================================================")
                    print("                               ",*select1[select-1])
                    print("===================================================================================================================")
                    print("         ")
                    added_list(a,row,me)
                elif type_of=="4":
                    serial=1
                    select1=[]
                    lis5=[]
                    for i in rows:
                        if choise_list[3]==i[1]:
                            select1.append([serial,"|",i[2],"|",i[5],"|",i[3],"pieces only available"])
                            lis5.append([serial,i[2],i[5],i[3]+ " pieces only available"])
                            serial+=1
                    head=["ProductId","Productname","Cost","Available product"]
                    print(tabulate(lis5,headers=head,tablefmt='fancy_grid'))
                    select=int(input("Enter the serial number:"))
                    select_value=select1[select-1]
                    for i in rows:
                            if select1[select-1][2]==i[2]:
                                row=i
                    print("   ")
                    print("===================================================================================================================")
                    print("                              ",*select1[select-1])
                    print("===================================================================================================================")
                    print("   ")
                    added_list(select_value,row,me)
                elif type_of=="5":
                     return()
                elif type_of=="6":
                     viewerlis(me)
        

#This is for the buyer to see the list in the cart.
def view_add_to_cart(me):
     print("============================================ Welcome to Add to cart ===============================================")
     lis1=[]
     row=add_to_cart_read()
     row_product=product_read()
     for i in row:
        if i[1]==me[0]:
            for j in row_product:
                if j[0]==i[2]:
                    lis1.append([i[0],i[1],j[2],i[3],i[4]])
     head=["Serial no","Product","Product name","Cost","Quantity"]
     print(tabulate(lis1,headers=head,tablefmt='fancy_grid'))
     
     row_pro=[]
     for i in row:
        for j in row_product:
            if i[4]==j[6] and i[1]==j[2]:
                row_pro.append(j)   
     a=0
     for i in row:
       if i[3]!="cost":
            a+=int(i[3])
     print("1) Order\n2) Exit")
     z=True
     test=["1","2"]
     while z:  
        addto=input("Choose and enter an option from the above list :")
        if addto in test:
             z=False
        else:
             print("Enter valid option.")
     if addto=="1":
        print("Amount",a)
        for i in row_product:
            for j in row:
                if i[0]==j[2] and i[0]!="productId": 
                    i[3]=int(i[3])-int(j[4])       
        with open("product.csv","w",newline="") as seller:
            writer=csv.writer(seller)
            writer.writerows(row_product)
        buyorder=[]
        current_date = date.today() 
        row_order=buyerorder_read()
        with open("addtocart.csv","r+") as add:
                    reader=csv.reader(add)
                    first_row = next(reader)
                    if len(row_order)==1:
                        new_id=1
                    else:
                        last_id=int(row_order[-1][0])
                        new_id=last_id+1
                    for i in reader:
                        orderid=new_id
                        buyorder.append([new_id,i[1],current_date,a])  
                        break
        row_order_map=order_product()
        if len(row_order_map)==1:
            new1_id=1
        else:
            last1_id=int(row_order_map[-1][0])
            new1_id=last1_id+1
        buyer_order=[]
        for i in buyorder:
             if new_id==i[0]:
                  for j in row:
                       if j[2]!="productId":
                        buyer_order.append([new1_id,buyorder[0][0],j[2],j[4],j[3]])
                        new1_id+=1
        with open("order_product_mapping.csv","a+",newline="") as order:
                writer=csv.writer(order)
                writer.writerows(buyer_order)
        with open("buyerorder.csv","a+",newline="") as user:
                writer=csv.writer(user)
                writer.writerows(buyorder)
        order_produt_maping=[]
        row_order=order_product()
        with open("addtocart.csv","w+") as add:
                        writer=csv.writer(add)
                        writer.writerow(first_row)
        print(" ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("     Your order has been successfully registered")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("  ")
        viewerlis(me)           
     elif addto=="2":
          viewerlis(me)
     


#This is for the buyer to view the wishlist.
def view_wish(me):
    print("============================================ Welcome to wishlist ===============================================")
    serialno=1
    rows_wish_list=wish_list_read()
    rows_product=product_read()
    rows_addtocart=add_to_cart_read()
    show_wish_list=[]
    for i in rows_wish_list:
        if me[0]==i[1]:
            for j in rows_product:
                if j[0]==i[2]:
                    show_wish_list.append([serialno,j[0],j[2],j[5],j[3]+ " pieces only available",i[0]])
                    serialno+=1
    head=["Serial no","Product Id","Product name","Cost","Stock","Wishlist id"]
    print(tabulate(show_wish_list,headers=head,tablefmt='fancy_grid'))
    print("0) Home")
    while True:
        select=int(input("Enter the selected product's serial number:"))
        if select<=len(show_wish_list) and select>=0:
             break
    if select==0:
        viewerlis(me)
        return()
    print("1) Move to 'Add to cart'\n2) Home\n3) Exit")
    wishto=input("Choose and enter an option from the above list:")
    if wishto=="1":
         for i in show_wish_list:
            if i[0]==show_wish_list[select-1][0]:
                while True:
                    lis2=[i]
                    head=["Serial no","Product Id","Product name","Cost","Stock","Wishlist id"]
                    print(tabulate(lis2,headers=head,tablefmt='fancy_grid'))
                    quantity=input("Enter the number of items need to be added from the wishlist:")
                    if int(quantity)<=int(i[4][0]) and int(i[4][0])>=0 and int(quantity)>0:
                         break
                    elif int(quantity)<0:
                         print("Enter the valid number of items")
                if len(rows_addtocart)==1:
                    new_id=1
                else:
                    last_id=int(rows_addtocart[-1][0])
                    new_id=last_id+1
                with open("addtocart.csv","a") as add:
                    writer=csv.writer(add)
                    writer.writerow([new_id,me[0],i[1],i[3],quantity])
                for j in rows_wish_list :
                    if i[5]==j[0]:
                        point=rows_wish_list[int(i[5])]    
                        rows_wish_list.remove(point)
                serialno=1
                for j in rows_wish_list:
                    if j[0]!="id":
                        j[0]=serialno
                        serialno+=1

                with open("wishlist.csv","w") as add:
                    writer=csv.writer(add)
                    writer.writerows(rows_wish_list)
                print("1) Home\n2) Exit")
                while True:
                    move=input("Choose and enter an option from the above list:")
                    if move in ["1","2"]:
                         break
                if move=="1":
                    viewerlis(me)
                elif move=="2":
                    return()
    elif wishto=="2":
        viewerlis(me)
    elif wishto=="3":
         return()


#This is for the buyer to see the order list.
def view_order(me):
    print("======================================== My order list ==============================================")
    rows_buyerorder=buyerorder_read()
    rows_order_map=order_product()
    rows_productlist=product_read()
    my_list=[]
    for i in rows_buyerorder:
        if i[1]==me[0]:
            for j in rows_order_map:
                if i[0]==j[1]:
                    for k in rows_productlist:
                        if k[0]==j[2]:
                            my_product=k 
                
                    my_list.append([i[1],j[1],my_product[2],j[3],j[4],i[2]])
    head=["Buyer id","Order id","Product name","Count","Amount","Date"]
    print(tabulate(my_list,headers=head,tablefmt='fancy_grid'))
    print("1) Home\n2) Exit")
    while True:
        move=input("Choose and enter an option from the above list:")
        if move in ["1","2"]:
                break
        else:
             print("Enter the valid option")
    if move=="1":
        viewerlis(me)
    elif move=="2":
        return()

#This is for the buyer to see the landing page.
def viewerlis(me):
    print("===================================================================================================================")
    print("1) View product\n2) View 'Add to cart'\n3) View wishlist\n4) View order\n5) Exit")
    z=True
    test=["1","2","3","4","5"]
    while z:
        choose=input("Choose and enter an option from the above list:")
        if choose in test:
             z=False
        else:
             print("Enter the valid option")
    if choose=="1":
        view_product(me)
    elif choose=="2":
        view_add_to_cart(me)
    elif choose=="3":
        view_wish(me)
    elif choose=="4": 
        view_order(me)
    elif choose=="5":
        return()



# This is for the seller to add their product.
def addproduct(sellerdetail):
    print("================================= Add a product ==============================")
    print("You must give products only under these categories\n1)Dress\n2)Electronics\n3)Food\n4)Sports")
    z=True
    test=["Dress","Electronics","Food","Sports"]
    while z:
        categories=input("Enter the name of the product category:")
        name=categories.capitalize()
        if name in test:
             z=False
        else:
             print("Enter the correct category name")
    pname=input("Enter your product name:")
    while True:
        quantity=input("Enter the quantity of the product:")
        if int(quantity)>0:
             break
        else:
             print("Enter valid value")
    description=input("Enter your product description:")
    while True:
        cost=int(input("Enter the cost of the product:"))
        if int(cost)>0:
             break
        else:
             print("Enter the valid value")
    with open("product.csv","r+",newline="") as seller:
                rows=list(csv.reader(seller))
    if len(rows)==1:
        pro_id=1
    else:
        last_id=int(rows[-1][0])
        pro_id=last_id+1
    with open("product.csv","a",newline="") as file:
        writer=csv.writer(file)
        writer.writerow([pro_id,name,pname,quantity,description,cost,sellerdetail[0]])
    print("  ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("           Your product is added successfully")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("  ")
    print("1)Add another product\n2)Home")
    while True:
        option=input("Choose and enter an option from the above list:")
        if option in ["1","2"]:
             break
        else:
             print("Enter valid option")
    if option=="1":
            addproduct(sellerdetail)   
    elif option=="2":
            lis(sellerdetail)



# This is for the seller to see their product.
def vewsellerproduct(sellerdetail):
    print("=============================== My product list ================================================")
    rows_product= product_read()
    product=[] 
    serial=1
    for i in rows_product:
        if sellerdetail[0]==i[6]:
             product.append([serial,i[1],i[2],i[3],i[4],i[5]])
             serial+=1
    head=["Serial no","Product Category","Product name","count","Description","Cost"]
    print(tabulate(product,headers=head,tablefmt='fancy_grid'))
    print("1) Home\n2) Exit")
    while True:
        option=input("Choose and enter an option from the above list:")
        if option in ["1","2"]:
             break
        else:
             print("Enter valid option")
    if option=="1":
            lis(sellerdetail)   
    elif option=="2":
         return()


# This is for the seller to delete a product
def delete(sellerdetail):
        rows_product= product_read()
        product=[]
        for i in rows_product:
            if sellerdetail[0]==i[6]:
                product.append(i)
        head=["Product id","Product category","Product name","Count","Description","Cost","Phone number","Seller id"]
        print(tabulate(product,headers=head,tablefmt='fancy_grid'))
        i=True
        while i:
             serial=input("Enter the product id of the product needs to be deleted :")
             for i in product:
                  if serial==str(i[0]):
                    i=False
                    break
        product1=[]
        rows_product=  product_read()
        for  i in  rows_product:
                if sellerdetail[0]==i[6]:
                    product1.append(i)
        for i in rows_product:
             if i[0]==serial:
                  rows_product.remove(i)
        with open("product.csv","w",newline="") as seller:
                writer=csv.writer(seller)
                writer.writerows(rows_product)
        print(" ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("           Your product is deleted successfully")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("  ")
        print("1) Delete another product\n2) Home\n3) Exit")
        while True:
            option=input("Choose and enter an option from the above list:")
            if option in ["1","2","3"]:
                 break
        if option=="1":
             delete(sellerdetail)
        elif option=="2":
            lis(sellerdetail)
        elif option=="3":
             return()




# This is to see who buys what (which buyer buys a product)
def veiwsellerorder(sellerdetail):
        print("================================ My order list ===========================================")
        rows_buyerorder=buyerorder_read()
        rows_user=user_list()
        rows_order_map=order_product()
        rows_product=product_read()
        show_mainlist=[]
        for i in rows_order_map:
             for j in rows_product:
                  if i[2]==j[0] and j[6]==sellerdetail[0]:
                    show_list=[j[0],j[2],i[3],i[4]]
                    for row in rows_buyerorder:
                       if i[1]==row[0]:
                            for row_user in rows_user:
                                 if row_user[0]==row[1]:
                                      show_list+=[row_user[1],row_user[2],row_user[4],row_user[5]]
                                      show_mainlist.append(show_list)
        # print(show_mainlist)
        head=["Product id","Productname","Count","Amount","Customer name","Customer Mail id","Customer number","Customer address"]
        print(tabulate(show_mainlist,headers=head,tablefmt='fancy_grid'))          
        print("1) Home\n2) Exit")
        while True:
            move=input("Choose and enter an option from the above list:")
            if move in ["1","2"]:
                break
        if move=="1":
            lis(sellerdetail)
        elif move=="2":
            return()


# This is for the seller to update their product.
def updat_product(sellerdetail):
     rows_product=product_read()
     list_my_product=[]
     for i in rows_product:
          if i[6]==sellerdetail[0]:
               list_my_product.append(i)
     head=["Product id","Product Category","Product Name","Count","Description","Amount","Phone number","Seller id"]
     print(tabulate(list_my_product,headers=head,tablefmt='fancy_grid'))
     i=True
     select_product=[]
     while i:
        select=input("Enter the selected product's id :")
        for i in list_my_product:
            if str(i[0])==select:
                select_product=i
                head=["Product id","Product Category","Product Name","Count","Description","Amount","Phone number","Seller id"]
                print(tabulate([i],headers=head,tablefmt='fancy_grid'))
                i=False
                break
     print("1)Count\n2)Description\n3)Amount")
     choose=input("Choose and enter an option to update from the above list:")
     if choose=="1":
        while True:
            count=input("Enter the number of products need to be updated:")
            if count.isdigit()==True:
                 break
        select_product[3]=count
        for i in rows_product:
            if str(i[0])==select:
                i=select_product
     elif choose=="2":
        description=input("Enter your product description:")
        select_product[4]=description
        for i in rows_product:
            if str(i[0])==select:
                i=select_product
     elif choose=="3":
        while True:
            cost=input("Enter your product cost:")
            if cost.isdigit()==True:
                 break
        select_product[5]=cost
        for i in rows_product:
            if str(i[0])==select:
                i=select_product   
     with open("product.csv","w") as pro:
          writer=csv.writer(pro)
          writer.writerows(rows_product)
     print(" ")
     print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
     print("           Your product is updated successfully")
     print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
     print("  ")
     print("1) Main\n2) Exit")
     while True:
        move=input("Choose and enter an option from the above list:")
        if move in ["1","2"]:
            break
        else:
             print("Enter the valid option")
     if move=="1":
        lis(sellerdetail)
     elif move=="2":
        return()
          

     

# This is for the seller to view the landing page.
def lis(sellerdetail):
    print("===================================================================================================================")
    print("1.Add product\n2.Update product\n3.Delete product\n4.View product\n5.View order\n6.Exit")
    choose=input("Enter your option:")
    if choose=="1":
        addproduct(sellerdetail)
    elif choose=="2":
        updat_product(sellerdetail)
    elif choose=="3":
        delete(sellerdetail)
    elif choose=="4":
        vewsellerproduct(sellerdetail)
    elif choose=="5":
        veiwsellerorder(sellerdetail)
    elif choose=="6":
        return()
    else:
         print("Enter valid option")
         lis(sellerdetail)

# This is for user entry.
def openpage():  
    print("1) Sign in\n2) Sign up\n3) Exit")
    while True:
        option=input("Choose and enter an option from the above list:")
        if option in ["1","2","3"]:
            break
        else:
            print("Enter the valid option")
    if option=="2":
        create_account()
    elif option=="1":
        with open("user.csv","r") as users:
            rows=list(csv.reader(users))
        z=True
        while z:
            Email=input("Enter your email id:")
            for i in rows:
                if i[2]==Email:
                    if i[6]=="seller":
                         me=i
                         while True:
                            password=input("Enter your password:")
                            if password==me[3]:
                                print("========================================================================")
                                print("                           Welcome back")
                                print("========================================================================")
                                f=1
                                break
                            elif password!=me[3]:
                                print(" Please enter your correct pasword...........")
                         lis(me)
                    elif i[6]=="buyer":
                         me=i
                         while True:
                            password=input("Enter your password:")
                            if password==me[3]:
                                print("========================================================================")
                                print("                           Welcome back")
                                print("========================================================================")
                                f=1
                                break
                            elif password!=me[3]:
                                print("Please enter your correct pasword........")
                         viewerlis(me)
                    z=False
                    break
    elif option=="3":
         return()
    openpage()  
print("===================================================================================================================")
print("                                          Welcome to Nellai Mart ")
print("===================================================================================================================")
openpage()