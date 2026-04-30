from random import randint as rnd

def buy_ticket():
    ticket = rnd(1, 10)
    print(f'Номер билета - {ticket}')
    if ticket == 7:
        return "Выигрыш!🏆"
    return "Вы проиграли 😔... Попробуйте снова."

for i in range(3):
    print(buy_ticket())