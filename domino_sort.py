n=int(input())
dominos=[]
for i in range(n):
  dominos.append(int(input()))
swap=0
for i in range(n):
  for j in range(i+1,n):
    if dominos[i]>dominos[j]:
      swap+=1
print(swap)