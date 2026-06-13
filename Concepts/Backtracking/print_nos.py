def count(n):
    if n==10:
        return

    print(n,end=' ')
    count(n+1)

count(1)