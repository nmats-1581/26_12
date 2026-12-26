import numpy as np

a = np.loadtxt('№1.txt', comments='#')

print(np.min(a), np.max(a))

print((a>25).sum() + (a<18).sum())

b = a.reshape(10, 24)
print(b.mean(axis=1))

c = b.max(axis=1)
print(c)

t = a - a.mean()
s = 3*a.std()
print(a[np.abs(t)>s])
print((np.abs(t)>s).sum())
