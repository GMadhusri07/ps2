#  find the missing number in the list
# method-1
num=[1,3,5,7]
missing_number=[]
minimum=min(num)
maximum=max(num)
for i in range(minimum,maximum+1):    #1234567
    num_miss=True
    for j in range(len(num)):                  #1 3 5 7 
        if i==num[j]:                  #1==1
            num_miss=False
    if num_miss:
        missing_number.append(i)     
print(missing_number)

    # (or)
    # method-2

num=[1,3,5,7]
result=list(range(min(num),max(num)+1))
print(result)

# Take a dictionary with salaries and Find percentage of the salaries

details={
    "madhu":2000000,
    "manoj":5000000,                        #single/total*100
    "malasri":1000000
}
total=0
for key in details:
    total+=details[key]
details["percentage"]=(details[key]/total)*100
print(details)
    
