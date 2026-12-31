import hashlib, hmac, time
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
small32 = bytes(i % 251 for i in range(32))
print("sha256_32b=" + hashlib.sha256(small32).hexdigest())
n4=200000; acc4=0; t6=time.perf_counter_ns()
for _ in range(n4): acc4 += hashlib.sha256(small32).digest()[0]
t7=time.perf_counter_ns()
print(f"sha256_32b_ns_per_hash={(t7-t6)//n4} acc={acc4}")
print("hmac_sha256_32b=" + hmac.new(small32, small32, hashlib.sha256).hexdigest())
n5=200000; acc5=0; t8=time.perf_counter_ns()
for _ in range(n5): acc5 += hmac.new(small32, small32, hashlib.sha256).digest()[0]
t9=time.perf_counter_ns()
print(f"hmac_sha256_32b_ns_per_hash={(t9-t8)//n5} acc={acc5}")
print("scrypt_n1024=" + hashlib.scrypt(pw, salt=salt, n=1024, r=8, p=1, dklen=32).hex())
n6=200; acc6=0; t10=time.perf_counter_ns()
for _ in range(n6): acc6 += hashlib.scrypt(pw, salt=salt, n=1024, r=8, p=1, dklen=32)[0]
t11=time.perf_counter_ns()
print(f"scrypt_n1024_ns_per_hash={(t11-t10)//n6} acc={acc6}")
