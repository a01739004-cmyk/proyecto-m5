import json, math, sys
F=[]
def add(cycle, **k): k["cycle"]=cycle; F.append(k)
S=lambda i: math.sin(2*math.pi*i/8)
C=lambda i: math.cos(2*math.pi*i/8)

# 1 idle / respiración (con miradas y parpadeo)
ex=["feliz","feliz","mira_izq","mira_izq","parpadeo","feliz","mira_der","risa"]
for i in range(8):
    add("01_respira", expr=ex[i], y=-0.25*(1-C(i))/2,
        armL={"z":-8-2*S(i)}, armR={"z":8+2*S(i)}, upper={"x":1.5*(1-C(i))/2},
        head={"z":2*S(i),"y":{"mira_izq":-14,"mira_der":14}.get(ex[i],0),"x":-2*(1-C(i))/2})
# 2 caminar
for i in range(8):
    a=28*S(i)
    add("02_camina", expr="feliz" if i!=5 else "parpadeo", legL={"x":a}, legR={"x":-a},
        armL={"x":-a,"z":-6}, armR={"x":a,"z":6}, upper={"y":-5*S(i),"x":3}, head={"y":4*S(i),"z":-2*S(i)})
# 3 correr
for i in range(8):
    a=48*S(i)
    add("03_corre", expr="decidido", legL={"x":a}, legR={"x":-a}, y=0.9*abs(C(i)),
        armL={"x":-62*S(i),"z":-10}, armR={"x":62*S(i),"z":10}, upper={"x":12,"y":-8*S(i)}, head={"x":-8,"y":5*S(i)})
# 4 saludar
ex=["feliz","feliz","risa","risa","feliz","guino","guino","feliz"]
for i in range(8):
    add("04_saluda", expr=ex[i], armR={"z":148+16*S(i),"x":-10}, armL={"z":-8},
        upper={"z":3*S(i)}, head={"z":-4+3*S(i),"y":-6})
# 5 saltar
J=[dict(expr="feliz"),
   dict(expr="decidido",upper={"x":16},head={"x":-10},armL={"x":45,"z":-10},armR={"x":45,"z":10}),
   dict(expr="decidido",y=2.5,air=1,armL={"z":-150},armR={"z":150},legL={"x":12},legR={"x":-8}),
   dict(expr="wow",y=6.5,air=1,armL={"z":-165},armR={"z":165},legL={"x":-14},legR={"x":10}),
   dict(expr="risa",y=8,air=1,armL={"z":-140},armR={"z":140},legL={"x":-22},legR={"x":20}),
   dict(expr="wow",y=5,air=1,armL={"z":-100},armR={"z":100},legL={"x":-8},legR={"x":8}),
   dict(expr="esfuerzo",upper={"x":14},head={"x":-8},armL={"z":-55,"x":-20},armR={"z":55,"x":-20}),
   dict(expr="risa",armL={"z":-15},armR={"z":15})]
for j in J: add("05_salta", **j)
# 6 presentar / explicar
P=[dict(expr="habla_a",armR={"z":88,"y":-25},head={"y":12}),
   dict(expr="habla_b",armR={"z":86,"y":-25},head={"y":14,"z":-2}),
   dict(expr="habla_a",armR={"z":65,"x":-35},head={"y":4}),
   dict(expr="habla_b",armL={"z":-48,"x":-22},armR={"z":48,"x":-22},upper={"x":-3}),
   dict(expr="risa",armL={"z":-62,"x":-28},armR={"z":62,"x":-28},upper={"x":-4},head={"x":4}),
   dict(expr="habla_a",armL={"z":-88,"y":25},head={"y":-14},),
   dict(expr="mira_izq",armL={"z":-86,"y":25},head={"y":-18,"z":2}),
   dict(expr="pensando",armR={"x":-125,"z":28},head={"z":7,"x":4},armL={"z":-8})]
for p in P: add("06_explica", **p)
# 7 celebrar
for i in range(8):
    add("07_celebra", expr="grito" if i%4 in (1,2) else "risa", y=1.8*abs(S(i)), air=1,
        armL={"z":-150-18*S(i)}, armR={"z":150-18*S(i)}, legL={"x":-8*abs(S(i))}, legR={"x":8*abs(S(i))},
        head={"z":6*S(i)}, upper={"z":-2*S(i)})
# 8 girar (vista 360)
for i in range(8):
    add("08_gira", expr="feliz" if i!=3 else "parpadeo", ry=-28+45*i, armL={"z":-10}, armR={"z":10}, head={"z":2*S(i)})
assert len(F)==64
json.dump(F,open(sys.argv[1],"w"),indent=0)
print(len(F))
