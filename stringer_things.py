n=int(input())
text=input()
unique_list=""
for i in range(n):
    if text[i] not in unique_list:
        unique_list+=text[i]
print(unique_list)
