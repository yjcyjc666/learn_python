import sys
print("当前解释器: ", sys.executable)
try:
    import cowsay
    print("cowsay: 可用(装进这间房了)")
    cowsay.cow("Hello RAG")
except ModuleNotFoundError:
    print("cowsay: 不可用(这间房还没装)")