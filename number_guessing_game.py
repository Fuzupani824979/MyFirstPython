import random

secretNumber = random.randint(1, 20)
guessCount = 0

print("Chào mừng bạn đến với trò chơi đoán số (từ 1 đến 20)!")

while True:
    try:
        guess = int(input("Nhập số bạn đoán: "))
        guessCount += 1
        
        if guess < secretNumber:
            print("Quá thấp! Hãy thử số lớn hơn.")
        elif guess > secretNumber:
            print("Quá cao! Hãy thử số nhỏ hơn.")
        else:
            print(f"Chúc mừng! Bạn đã đoán đúng số {secretNumber} sau {guessCount} lần đoán.")
            break
    except ValueError:
        print("Lỗi: Vui lòng chỉ nhập số nguyên!")
