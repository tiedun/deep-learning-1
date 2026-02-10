class Man:
    def __init__(self, name):
        self.name = name
        print("Initialised!")

    def hello(self):
        print(f"Hello~ {self.name}")

    def goodby(self):
        print(f"Goodby~ {self.name}")

if __name__ == "__main__":
    tom = Man("Tom")
    tom.hello()
    tom.goodby()
