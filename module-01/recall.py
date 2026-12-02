# 1. What does input() always return? How do you turn it into a whole number, and into a decimal?
# 2. The rules for if / elif / else: which one takes a condition, which doesn't, and what does "the first True wins" mean?
# 3. Why does age >= 18 and <= 59 fail? Write the correct version.
# 4. The gym bill decision without a loop: ask age and months, then sorry for under 18, full price for 18–59, and 20% off for 60+.

# Answers

# 1. input() always returns a string after a user enters something. We turn anything into a number or a whole number by using int and for decimal we will use float()  
# 2. if takes the condition, else, if the first rue wins then it prints the things that we have mentioned in the first condition
# 3. The first one age >=18 fails because <= 59 already covers anything below 59 unless we want to present something else below 18 and also it doesn't have the age variable I forgot the exact term name but it will show an error because <=59 doesn't have age beside it. 

# I'm just going to add the same condion given by you but I'd write it differently.

# age = int(input("Please enter your age: "))  

# if age >=18 and age <=59:
#     print("Hi person!")

# 4. age = int(input("What's your age?: "))
#    months = int(input("For how many months do you want to subscribe for?: "))
#    if age <18:
#       print("Sorry")
#    elif age <=59: 
#       print("Full Price")
#    else:
#       print("20% off for 60+")    

# The above is exactly coded for how you gave me but price per month is not mentioned so here is how I'd do it:

#    age = int(input("What's your age?: "))
#    months = int(input("For how many months do you want to subscribe for?: "))
#    monthly_fee = 1000   
#    normal_sub = months*monthly_fee
#    disc = normal_sub*0.8
#    if age <18:
#       print("Sorry")
#    elif age <=59: 
#       print(f"Your subscipiton total is {normal_sub}")
#    else:
#       print(f"20% off for 60+ so your subscription total is {disc}")   



# -------------------- Chapter 8 recall -------------------

# Recall: 10 minutes, blank page, no looking:
# 1. cart = ["tea", "samosa"]. Write the lines to print the first item, print the last item using -1, 
# and add "coffee". What does x = cart.append("coffee") put in x?

# cart = ["tea", "samosa"]
# print(cart[0])
# print(cart[-1])
# cart.append("coffee")
# x = cart.append("coffee")

# What does x = cart.append("coffee") put in x? - Nothing, it will show None because append doesn't return anything.



# 2. Show 554.2525 with 2 decimals both ways. Which gives a number, and which gives text?

# print(round(554.2525, 2)) # gives a number
# print(f"{554.2525:.2f}") # gives text

# 3. A loop needs to print 1. Ravi - 78 - Pass for each student.
#  Why do you store "Pass" in a variable instead of printing it straight away?

# We store it in a variable to check if the student has passed or failed based on another condition we set for passing marks.


# 4. For items = ["tea", "samosa", "coffee"], what values does i take in for i in range(len(items)):? 
# What is items[i] in the second round?

# i takes the number value like counting, in the second round i will be samosa.



# 5. What do "tea" in cart and "pizza" not in cart give?

# tea in cart will be true and pizza false and based on it we can use it in if statements to check if the item is in the cart or not.