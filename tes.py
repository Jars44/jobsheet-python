# Re-inisialisasi karena environment reset

# Representasi game sederhana berdasarkan deskripsi user
class Game:
    def __init__(self):
        self.map = [
            ['x', '#', 'x', '#', 'x'],
            ['#', 'h', ' ', 't', '#'],
            ['x', '#', 'x', ' ', 'x'],
            ['g', 'i', ' ', 'i', '#'],
            ['x', '#', 'x', '#', 'x'],
        ]
        self.hero_pos = (1, 1)  # baris, kolom
        self.item_collected = False
        self.died = False

    def print_map(self):
        for row in self.map:
            print("".join(f"[{c}]" for c in row))
        print()

    def move(self, direction):
        if self.died:
            print("Game over! Restart game to try again.")
            return

        move_offset = {
            'up': (-1, 0),
            'down': (1, 0),
            'left': (0, -1),
            'right': (0, 1),
        }

        if direction not in move_offset:
            print("Arah tidak dikenali.")
            return

        row, col = self.hero_pos
        dr, dc = move_offset[direction]

        # Hero berjalan 2 langkah ke titik t
        for step in range(2):
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < len(self.map) and 0 <= new_col < len(self.map[0]):
                if self.map[new_row][new_col] == '#':
                    self.died = True
                    print("💀 Hero menabrak duri! Game over.")
                    return
                elif self.map[new_row][new_col] in [' ', 't', 'i']:
                    self.map[row][col] = ' '
                    row, col = new_row, new_col
                    if self.map[row][col] == 'i':
                        self.item_collected = True
                        print("💎 Diamond berhasil diambil!")
                    self.map[row][col] = 'h'
                elif self.map[row][col] == 'x':
                    print("Tembok! tidak bisa lewat")
                elif self.map[row][col] == 'g':
                    print("Menang!")
            else:
                self.died = True
                print("💀 Hero keluar dari peta! Game over.")
                return

        self.hero_pos = (row, col)

# Simulasi permainan
game = Game()
while True:
    game.print_map()
    
    print("1. Kiri")
    print("2. Kanan")
    print("3. Atas")
    print("4. Bawah")

    pilihan = input("\nPilih arah: (1-4): ")
    
    if pilihan == "1":
        game.move("left")
    elif pilihan == "2":
        game.move("right")
    elif pilihan == "3":
        game.move("up")
    elif pilihan == "4":
        game.move("down")
    else:
        print("\nPilihan tidak valid")