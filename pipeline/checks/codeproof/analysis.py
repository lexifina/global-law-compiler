from finalpanel import *
import screen3
def data():
    a,t,u=finalpanel()
    ok=screen3.allowed();b=list(filter(ok,a))
    assert digest(json.dumps([x["tag"] for x in b]))=="67a1fa076a29e60c870eb2e7391be6d209075598b9a7e632ddfb0d3be7c064f0"
    return b,t,u
