print("welcome to chapter 5. here all 5 programs are done!")
x=float(input("enter the number you want to use i.e. 5.2 or 5.3:"))
def two_way():
    x=[1,3,5,7,9,11,13,14]
    y=[6,8,10,12,13,15,17,18,20]
    n=[]
    if x[0]<y[0]:
        n.append(x[0])
        x.pop(0)
    else:
        n.append(y[0])
        y.pop(0)
    while x!=[] and y!=[]:
        if x[0]<y[0]:
            n.append(x[0])
            x.pop(0)
        else:
            n.append(y[0])
            y.pop(0)
    print(n)
def selection_sort():
  x=[3,18,5,94,53,26,62,8,2,65,84]
  k=len(x)
  j=k
  n=0
  while k>0:
    l=x[n]
    for i in range(n,j):
      if l>x[i]:
        l=x[i]
        x[i]=x[n]
        x[n]=l
    k=k-1
    n=n+1
  print(x)
def exchange_sort():
  x=[20,35,18,8,37,54,34,14,41,3,39]
  k=len(x)
  while k>0:
    for i in range(0,k-1):
      while x[i]>x[i+1]:
        swap=x[i]
        x[i]=x[i+1]
        x[i+1]=swap
    k=k-1
  print(x)
def insertion_sort():
  arr=[20,35,18,8,37,54,34,14,41,3,39]
  for i in range(1, len(arr)):
    key=arr[i]
    j=i-1
    while j>=0 and arr[j]>key:
      arr[j+1]=arr[j]
      j-=1
    arr[j+1] = key
  print(arr)
def shell_sort():
  x=[20,35,18,8,37,54,34,14,41,3]
  k=len(x)//2
  while k>0:
    for i in range(k,len(x)):
      l=x[i]
      j=i
      while j>=k and x[j-k]>l:
        x[j]=x[j-k]
        j-=k
      x[j]=l
    k//=2
  print(x) 
if x==5.1:
  two_way()
elif x==5.2:
  selection_sort()
elif x==5.3:
  exchange_sort()
elif x==5.4:
  insertion_sort()
elif x==5.5:
  shell_sort()
print("the future is in bright hands!") 