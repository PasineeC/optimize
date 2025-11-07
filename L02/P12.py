def collect_data():
    observations = []
    counts = []
    
    while True:
        name = input("Observation:")  # ถามชื่อ
        if name == "":                 # ถ้าผู้ใช้กด Enter ไม่ใส่อะไรเลย → จบ loop
            break
        count = int(input("Found:"))   # ถามจำนวน
        observations.append(name)
        counts.append(count)

    return observations, counts

# observ, counting = collect_data()
# print(observ)
# print(counting)