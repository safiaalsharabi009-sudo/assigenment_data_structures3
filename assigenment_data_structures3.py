#مصفوفه ثنائيه الابعاد بسيطه
matrix = [
    [1,2],
    [3,4]
]

#طباعه المصفوفه الاصليه
print(matrix)


#1اضافه صف 
matrix.append([5,6])
print(matrix)


#2اضافه عمود
for row in matrix:

    row.append(9)
    print(matrix)


#3التعديل ع عنصر
matrix[0][1] = 99
print(matrix)


#4البحث عن عنصر
value = 3
found = False

for i in range(len(matrix)):
     for j in range(len(matrix[i])):
        if matrix[i][j] == value:
            print(f"value: {value} found in:row{i} column{j}\n")
        found = True

        if not found:
             print(f"value {value} don't found")

 #5 حذف عمود(حذف العمود رقم 1) 
for row in matrix:
     del row[1]
print(matrix)


 