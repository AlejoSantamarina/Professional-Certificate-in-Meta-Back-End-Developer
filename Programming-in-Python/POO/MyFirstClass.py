class MyFirstClass:
    index = "Autor-libro"

    def __init__(self):
        print("Quien escribio esto?")
    def hand_list(self, philosopher, book):
        print(MyFirstClass.index)
        print(philosopher + " wrote the book: " + book)

whodunnit = MyFirstClass()
whodunnit.hand_list("Sun Tzu", "El arte de la guerra")

