
class Burger(MenuItem):
    def __init__(self, name, description, category, is_available, patty_type, extras, bun_type):
        super().__init__(name, description, category, is_available)
        self.patty_type = patty_type
        self.extras = extras
        self.bun_type = bun_type

    def prepare(self):
        super().prepare()
        print(f'{self.patty_type} go‘shtli burger\nQoshimchalar: {self.extras}\n{self.bun_type} non bilan tayyorlanmoqda.')

    def serve(self):
        super().serve()
        print(f'{self.name} burger stolga qo‘yildi')

    def info(self):
        super().info()
        print(f'Go‘sht turi: {self.patty_type}')
        print(f'Qo‘shimchalar: {self.extras}')
        print(f'Non turi: {self.bun_type}')
