if __name__=='__main__':
    import random


    def monty_hall_simulation(num_trials=100000):
        """模拟羊车门问题"""
        switch_wins = 0  # 更换选择获胜的次数
        stick_wins = 0  # 坚持选择获胜的次数

        for _ in range(num_trials):
            # 随机放置汽车（0代表汽车，1和2代表山羊）
            car_position = random.randint(0, 2)

            # 参赛者随机选择一扇门
            player_choice = random.randint(0, 2)

            # 主持人打开一扇有山羊的门（不能是参赛者选择的门，也不能是有汽车的门）
            doors_with_goats = [i for i in range(3) if i != player_choice and i != car_position]
            host_opens = random.choice(doors_with_goats)

            # 参赛者更换选择（选择剩下的那扇门）
            remaining_doors = [i for i in range(3) if i != player_choice and i != host_opens]
            switched_choice = remaining_doors[0]

            # 统计获胜情况
            if player_choice == car_position:
                stick_wins += 1
            if switched_choice == car_position:
                switch_wins += 1

        # 计算概率
        stick_prob = stick_wins / num_trials
        switch_prob = switch_wins / num_trials
        return stick_prob, switch_prob
    # 运行模拟
    num_simulations = 100000
    stick_prob, switch_prob = monty_hall_simulation(num_simulations)

    print("羊车门问题模拟结果")
    print("=" * 40)
    print(f"模拟次数: {num_simulations}")
    print(f"坚持选择获胜的概率: {stick_prob:.4f} ({stick_prob * 100:.2f}%)")
    print(f"更换选择获胜的概率: {switch_prob:.4f} ({switch_prob * 100:.2f}%)")
    print("=" * 40)
    print("结论: 参赛者更换选择后能显著增加猜中汽车的机会！")
    print("班级： 软工一班")
    print("姓名： 蔡东兴")
    print("学号： 2415304133")