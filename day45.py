import numpy as np
def cosine(a, b):
    da = np.linalg.norm(a)
    db = np.linalg.norm(b)
    if da == 0 or db == 0:
        return 0.0
    return round(float(np.dot(a, b) / (da * db)), 4)
猫 = np.array([1, 1, 1, 1, 1, 1])
狗 = np.array([1, 1, 1, 1, 1, 1])
电脑 = np.array([0, 0, 0, 0, 0, 0])
老虎 = np.array([1, 0, 1, 0, 1, 1])
狮子 = np.array([1, 0, 1, 0, 1, 1])
兔子 = np.array([1, 0, 1, 1, 1, 1])
金鱼 = np.array([0, 0, 0, 1, 0, 0])
鹦鹉 = np.array([0, 1, 0, 1, 1, 1])
仓鼠 = np.array([1, 0, 0, 1, 1, 1])
蛇 = np.array([0, 0, 0, 1, 0, 1])
pairs = [["狗", 狗], ["蛇", 蛇], ["老虎", 老虎], ["狮子", 狮子], ["兔子", 兔子], ["金鱼", 金鱼], ["鹦鹉", 鹦鹉], ["仓鼠", 仓鼠],
          ["电脑", 电脑]]   
results = []
for name, v in pairs:
    results.append([name, cosine(猫, v)])
results.sort(key=lambda x: x[1], reverse=True)
for r in results:
    print(r)