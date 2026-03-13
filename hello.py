print("안녕하세요! 파이썬 공부를 시작합니다.")
name = "서희"
print(f"{name}님, 환영합니다!")
class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 50
        self.happiness = 50

    def feed(self):
        self.hunger -= 10
        print(f"🍚 {self.name}에게 밥을 줬습니다. (허기: {self.hunger})")

    def play(self):
        self.happiness += 10
        self.hunger += 5
        print(f"🎾 {self.name}과 놀았습니다. (행복도: {self.happiness})")

    def status(self):
        print(f"--- 📊 {self.name} 상태 ---")
        print(f"허기: {self.hunger} | 행복도: {self.happiness}")

my_pet = Pet("파이")
while True:
    print("\n1. 밥주기 2. 놀아주기 3. 상태확인 4. 종료")
    choice = input("선택: ")
    
    if choice == '1': my_pet.feed()
    elif choice == '2': my_pet.play()
    elif choice == '3': my_pet.status()
    elif choice == '4': break