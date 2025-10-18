import random

# 用列表生成式产生所有52张牌
suits = ["红桃", "黑桃", "梅花", "方块"]
ranks = [2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A"]
cards = [(rank, suit) for suit in suits for rank in ranks]


# 乱序洗牌
def shuffle_cards():
    """洗牌函数"""
    shuffled = cards.copy()
    random.shuffle(shuffled)
    return shuffled


# 定义牌面大小映射
rank_values = {
    2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10,
    "J": 11, "Q": 12, "K": 13, "A": 14
}

#基于AI生成代码
def compare_cards(card1, card2):
    """比较两张牌的大小"""
    rank1, suit1 = card1
    rank2, suit2 = card2

    value1 = rank_values[rank1]
    value2 = rank_values[rank2]

    if value1 > value2:
        return "你赢了！"
    elif value1 < value2:
        return "我赢了！"
    else:
        return "打平。"
def main():
    current_deck = shuffle_cards()
    while True:
        try:
            usr_input = int(input("请输入牌数(0-51):"))
            break
        except ValueError:
             print("请输入有效数字")
    usr_card = current_deck.pop(usr_input)
    print(f"你抽到的牌是:{usr_card[1]}{usr_card[0]}")
    com_card = current_deck.pop(random.randint(0,len(current_deck)-1))
    print(f"我抽到的牌是:{com_card[1]}{com_card[0]}")
    print(compare_cards(usr_card, com_card))
    print("软工一班 蔡东兴 2415304133")
if __name__ == "__main__":
    main()