class board:
    def __init__ (self,path):
        self.path = path
        self.data = {}
    def load (self):
        import json
        with open(self.path, "r", encoding="utf-8") as f:
            back = json.load(f)
            self.data = back
            return self.data
def make_summary(report):
    return{"城市数":report["城市数"],
           "跳过数":report["跳过数"],
           "榜首":report["降序排名"][0][0],
           "温差":round(report["统计"]["最高"][1] - report["统计"]["最低"][1], 2)}
def main():
      import json
      b = board("day39_board.json")
      report = b.load()
      summary = make_summary(report)
      with open("day40_blind.json", "w", encoding="utf-8") as f:
          json.dump(summary, f, ensure_ascii=False, indent=2)
      with open("day40_blind.json", "r", encoding="utf-8") as f:
          back = json.load(f)
      print("一致:", back == summary)
      print(summary)
if __name__ == "__main__":
    main()