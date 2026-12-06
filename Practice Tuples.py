x = (
    (101, "Aman", 98),
    (102, "Medhaansh", 93),
    (103, "Riya", 89),
    (104, "Kabir", 95),
    (105, "Ananya", 84)
)
print ("S.No","Roll No.","Name","Marks")
for i in range(0,len(x)):
    print((i+1),'\t',x[i][0],'\t',x[i][1],'\t',x[i][2])