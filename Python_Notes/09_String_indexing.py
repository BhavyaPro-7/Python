# indexing = accessing elements of a sequence using [](indexing operations)
#            [start:end:step]
credit_number="1234-5678-91011"
# indexing  ---0 1 2 3 4 5 6 7 8 9
#also indexing- -9-8-7-6-5-4-3-2-1
print(credit_number[0])
print(credit_number[0:10:2])
credit_number=credit_number[::-1]# this reverses the string
