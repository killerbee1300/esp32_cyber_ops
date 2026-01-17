import hashlib

def diff_bins(a,b):
    da=open(a,"rb").read()
    db=open(b,"rb").read()
    return {
        "size_a":len(da),
        "size_b":len(db),
        "hash_a":hashlib.sha256(da).hexdigest(),
        "hash_b":hashlib.sha256(db).hexdigest(),
        "changed": sum(1 for i in range(min(len(da),len(db))) if da[i]!=db[i])
    }
