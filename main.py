# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

def check_card(cards):
    account_number=input('Enter account number: ')
    card=cards.get(account_number)
    if not card:
        print('Karta mavjud emas')
        return None
    tries=0
    while tries<3:
        pin=input('Pin kodni kiriting:')
        if pin==card['pin']:
            print('Pin kod togri')
            return card

        else:
            tries+=1
            print('Pin kod notogri',3-tries,'ta urinish qoldi')
    print('3 ta xato urinish. Kirish rad etildi')
    return None

def show_balance(card):
    print('Balans:',card['balance'])

def deposit(card):
    try:
        amount=float(input('Summmani kiriting:').strip())
        card['balance']+=amount
        print('Yangi balans:',card['balance'])
        # with open('bank.json', 'w') as f:
        #     json.dump(cards, f, indent=4)

    except:
        print('Iltimos,raqam kiriting')

def withdraw(card):
    try:
        amount = float(input('Summani kiriting:').strip())
        if amount>card['balance']:
            print('Hisobda pul yetarli emas')
        else:
            card['balance']-=amount
            print('Yangi balans:',card['balance'])
            # with open('bank.json', 'w') as f:
            #     json.dump(cards, f, indent=4)

    except:
        print('Iltimos,raqam kiriting')

def enable_sms(card):
    card['sms_xizmati']='yoniq'
    print('Sms xizmati ulandi')
    # with open('bank.json', 'w') as f:
    #     json.dump(cards, f, indent=4)


def disable_sms(card):
    card['sms_xizmati']='ochiq'
    print('Sms xizmati ochirildi')
    # with open('bank.json', 'w') as f:
    #     json.dump(cards, f, indent=4)


def add_card(cards):
    name=input('Name:')
    balance=float(input('Balance:'))
    account_number=input('Karta raqami:')
    expiry_date=input('Expiry date:')
    bank_name=input('Bank name:')
    pin=input('Pin:')
    s={
        account_number:{
            'name':name,
            'balance':balance,
            'account_number':account_number,
            'expiry_date':expiry_date,
            'bank_name':bank_name,
            'pin':pin,
            'sms_xizmati':'ochiq'
        }
    }
    cards.update(s)
    # with open('bank.json', 'w') as f:
    #     json.dump(cards, f, indent=4)


def card_menu(card):
    while True:
        kod=input(' 1.Balansni korish \n 2.Hisobni toldirish \n 3.Pul yechib olish \n 4.Sms xizmatini yoqish \n 5.Sms xizmatini ochirish \n 6.Karta qoshish \n 7.Chiqish')
        if kod=='1':
            show_balance(card)
        elif kod=='2':
            deposit(card)
        elif kod=='3':
            withdraw(card)
        elif kod=='4':
            enable_sms(card)
        elif kod=='5':
            disable_sms(card)
        elif kod=='6':
            add_card(card)
        elif kod=='7':
            break

# with open('bank.json','w') as f:
#     json.dump(cards,f,indent=4)
#
# cards = load_cards()           # load all cards
# card = check_card(cards)       # login
# if card:
#     card_menu(card)
