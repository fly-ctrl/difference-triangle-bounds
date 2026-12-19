"""Verify the five-row input and the 31-ruler example. No search or imports from prior work."""
from itertools import combinations
from pathlib import Path
import sys

# Offsets to MARKS, in the order used in the proof.
D = ((0,-2,-2,-1,0), (0,-1,0,-2,-2), (0,0,2,2,1),
     (0,1,-1,1,-1), (0,2,1,0,2))


def require(test, why):
    if not test:
        raise ValueError(why)


def check_matrix(matrix):
    require(len(matrix)==5 and all(len(r)==5 and r[0]==0 for r in matrix), "wrong shape")
    for i,j in combinations(range(5),2):
        require(sorted(r[j]-r[i] for r in matrix)==[-2,-1,0,1,2], "offsets")


def expand(old):
    # Here the small factor always has one row. The multiplier is always five.
    n = len(old)
    new = [(1, 5*n-2, 5*n, 2)]
    for row in old:
        new.extend(tuple(5*g+d[h+1]-d[h] for h,g in enumerate(row)) for d in D)
    return new


def invariant(aux):
    n = len(aux)
    low, middle, high = [], [], []
    for a,p,q,b in aux:
        low.extend([a,b])
        middle.extend([p,p+a,q,q+b])
        high.extend([p+q,p+q+a,p+q+b,p+q+a+b])
    require(sorted(low)==list(range(1,2*n+1)), "first band")
    for band,missing in [(middle,n),(high,2*n)]:
        require(sorted(band)==[i for i in range(-2*n,2*n+1) if i!=missing],"signed band")


def finish(aux):
    h = 4*len(aux)+1
    return [(0,a,a+p+h,a+p+q+2*h,a+p+q+b+2*h) for a,p,q,b in aux]


def verify(rows, n):
    require(n>0 and len(rows)==n, "wrong row count")
    counts = [0]*(10*n+2)
    for r in rows:
        require(len(r)==5 and r[0]==0 and all(type(x) is int for x in r)
                and sorted(set(r))==list(r) and r[-1]<=10*n+1, "bad ruler")
        for x,y in combinations(r,2):
            counts[y-x] += 1
    require(counts[0]==0 and counts[5*n+1]==0 and counts.count(1)==10*n,"distance profile")
    require(max(r[-1] for r in rows)==10*n+1 and
            sum(r[-1] for r in rows)==9*n*n+2*n,"objectives")


def read_example(text):
    first,*data=text.splitlines()
    require(first=="31", "header")
    rows = [tuple(map(int,line.split())) for line in data]
    verify(rows,31)
    return rows


def run():
    example = read_example(Path(__file__).with_name("n31.txt").read_text(encoding="ascii"))
    check_matrix(D)
    print("PASS: n=31 certificate, ten column pairs")
    aux = []
    invariant(aux)
    for j in range(1,6):
        aux = expand(aux)
        n = (5**j-1)//4
        invariant(aux)
        rows = finish(aux)
        verify(rows,n)
        if j==3:
            require(sorted(rows)==sorted(example),"example differs")
        print(f"j={j} n={n} M={10*n+1} S={9*n*n+2*n} missing={5*n+1}")
    print("PASS: finite checks and recurrence examples")


if __name__=="__main__":
    if len(sys.argv)==1:
        run()
    elif len(sys.argv)==2 and sys.argv[1] in ["1","2","3","4","5"]:
        aux = []
        for _ in range(int(sys.argv[1])):
            aux = expand(aux)
        print(len(aux))
        for row in finish(aux):
            print(*row)
    else:
        raise SystemExit("Usage: python3 verify.py [1|2|3|4|5]")
