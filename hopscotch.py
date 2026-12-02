n,k=map(int,input().split())

tur_sayisi=(k - 1) // (n - 1)
kalan=(k - 1) % (n - 1)

if tur_sayisi % 2 == 0: 
    satir= 1 + kalan
else:
    satir= n - kalan

if satir % 2 ==1:
    print((3 * satir - 1) // 2)#3 (1-4-7)
else:
    cift=(3*satir) // 2
    print(cift -1,cift)


