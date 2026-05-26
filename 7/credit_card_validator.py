# Python code for credit card validator
# 1. Remove any '-' or ' '
# 2. Add all digits in the odd places from right to left 
# 3. Double every second digit(even) from right to left, if result is 2 digit number, add to get a single digit number.
# 4. Sum of the totals of step 2 & 3
# 5. if sum is divisible by 10 , credit card# is valid. 

sum_odd_digits=0
sum_even_digits=0
total=0

# step1
card_number = input("enter card number#: ")
card_number = card_number.replace("-", "")
card_number = card_number.replace(" ", "")
card_number = card_number[::-1] # revers the card number get digits from right to left
print(card_number)

#step2

for x in card_number[::2]:
    sum_odd_digits += int(x) # x is string, need to typecast to int to perform sum

#step3
for x in card_number[1::2]:
    x = int(x) * 2
    if x >=10:
        sum_even_digits += (1 + (x%10)) # if sum is 18 then 18 %10 = 8 and plus 1 = 9 
    else :
        sum_even_digits +=x

#step 4
total = sum_odd_digits + sum_even_digits

# step 5
if total % 10 == 0:
    print("valid")
else:
    print("invalid")

