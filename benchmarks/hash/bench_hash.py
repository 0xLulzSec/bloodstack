import hashlib, time
print("sha256_abc=" + hashlib.sha256(b"abc").hexdigest())
print("sha256_empty=" + hashlib.sha256(b"").hexdigest())
data = bytes(i % 251 for i in range(65536))
print("sha256_64k=" + hashlib.sha256(data).hexdigest())
for _ in range(5): hashlib.sha256(data).digest()
n=2000; acc=0; t0=time.perf_counter_ns()
for _ in range(n): acc += hashlib.sha256(data).digest()[0]
t1=time.perf_counter_ns()
print(f"sha256_64k_ns_per_hash={(t1-t0)//n} acc={acc}")
small = bytes(i % 251 for i in range(64))
n2=200000; acc2=0; t2=time.perf_counter_ns()
for _ in range(n2): acc2 += hashlib.sha256(small).digest()[0]
t3=time.perf_counter_ns()
print(f"sha256_64b_ns_per_hash={(t3-t2)//n2} acc={acc2}")
pw=b"correct horse battery staple"; salt=b"0123456789abcdef"
print("pbkdf2_10k=" + hashlib.pbkdf2_hmac("sha256", pw, salt, 10000, 32).hex())
n3=200; acc3=0; t4=time.perf_counter_ns()
for _ in range(n3): acc3 += hashlib.pbkdf2_hmac("sha256", pw, salt, 10000, 32)[0]
t5=time.perf_counter_ns()
print(f"pbkdf2_10k_ns_per_hash={(t5-t4)//n3} acc={acc3}")
