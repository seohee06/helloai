print("안녕하세요! 파이썬 공부를 시작합니다.")
name = "서희"
print(f"{name}님, 환영합니다!")
import random

target = random.randint(1, 100)
count = 0
print("🤖: 1부터 100 사이의 숫자를 생각했어. 맞춰봐!")

while True:
    guess = int(input("숫자 입력: "))
    count += 1
    
    if guess == target:
        print(f"🎉 정답이야! {count}번 만에 맞췄어. 대단한걸?")
        break
    elif guess < target:
        print("⬆️ UP! 더 큰 숫자야.")
    else:
        print("⬇️ DOWN! 더 작은 숫자야.")