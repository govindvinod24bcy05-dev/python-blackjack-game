def blackjack():
    user=[]
    dealer=[]
    for a in range(2):
        user.append(cards[random.randint(0,12)])
        dealer.append(cards[random.randint(0,12)])
    print(f"YOUR HAND: {user}, YOUR SUM: {sum(user)}")
    print(f"COMPUTER'S FIRST CARD: {dealer[0]}")
    ch = input("type 'y' to get another card and 'n' to stand.").lower()
    if sum(user) == 21:
        print("CONGRATULATIONS, YOU HIT A BLACKJACK. YOU WIN!!!")
        print("GAME OVER")
    else:
        if ch == 'y':
            user.append(cards[random.randint(0,12)])
            total = sum(user)
            if sum(dealer) == 21:
                print(f"YOUR SUM IS {total}.")
                print(f"DEALER'S SUM IS {sum(dealer)}.")
                print("DEALER HIT A BLACKJACK, YOU LOSE!!!")
                print("GAME OVER!!!")
            elif sum(dealer) > 21:
                print(f"YOUR SUM IS {total}.")
                print(f"DEALER'S SUM IS {sum(dealer)}.")
                print("YOU WIN!!!")
                print("GAME OVER!!!")
            else:
                if total > 21:
                    print(f"YOUR SUM IS {total} AND EXCEEDED 21.")
                    print("YOU GOT BUSTED!!!")
                    print("GAME OVER!!!")
                else:
                    if total > sum(dealer):
                        print(f"YOUR SUM IS {total}.")
                        print(f"DEALER'S SUM IS {sum(dealer)}.")
                        print("YOU WIN!!!")
                        print("GAME OVER!!!")
                    elif total == sum(dealer):
                        print(f"YOUR SUM IS {total}.")
                        print(f"DEALER'S SUM IS {sum(dealer)}.")
                        print("PASS")
                    else:
                        print(f"YOUR SUM IS {total} AND DEALER'S SUM IS {sum(dealer)}.")
                        print("YOU LOSE!!!")
                        print("GAME OVER!!!")
                
        elif ch == "n":
            if sum(dealer) == 21:
                print(f"YOUR SUM IS {sum(user)}.")
                print(f"DEALER'S SUM IS {sum(dealer)}.")
                print("DEALER HIT A BLACKJACK, YOU LOSE!!!")
                print("GAME OVER!!!")
            elif sum(dealer) > 21:
                print(f"YOUR SUM IS {sum(user)}.")
                print(f"DEALER'S SUM IS {sum(dealer)}.")
                print("YOU WIN!!!")
                print("GAME OVER!!!")
            else:
                if sum(user)>sum(dealer):
                    print(f"YOUR SUM IS {sum(user)}.")
                    print(f"DEALER'S SUM IS {sum(dealer)}.")
                    print("YOU WIN!!!")
                    print("GAME OVER!!!")
                elif sum(user) == sum(dealer):
                    print(f"YOUR SUM IS {sum(user)}.")
                    print(f"DEALER'S SUM IS {sum(dealer)}.")
                    print("PASS")
                else:
                    print(f"YOUR SUM IS {sum(user)} AND DEALER'S SUM IS {sum(dealer)}.")
                    print("YOU LOSE!!!")
                    print("GAME OVER!!!")
    if input("do you wanna continue?[y/n]:").lower() == 'y':
        blackjack()
    
import random
import art
print(art.logo)
print("\n")
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
blackjack()
