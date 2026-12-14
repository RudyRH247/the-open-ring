
import datetime
w = [datetime.date(y,12,28).isocalendar()[1] for y in range(2000,2400)]
n = len(w)
d = {k: sum(w[i] != w[(i+k)%n] for i in range(n)) for k in range(1,n)}
b = min(d.values())
print(n, w.count(53), b, [k for k,v in d.items() if v==b])

