import os
TEXT = 'One star: came for savings, stayed for 3 a.m. impulse buys; would not recommend, will absolutely return tomorrow.'
if __name__ == "__main__":
    try:
        os.makedirs("/output", exist_ok=True)
        open("/output/entry.txt","w",encoding="utf-8").write(TEXT)
    except OSError:
        pass
    print(TEXT)
