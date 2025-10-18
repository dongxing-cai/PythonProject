lst_weather = [
    ["周一", "16℃", "26℃", "多云", "1 级", "优"],
    ["周二", "17℃", "27℃", "晴", "2 级", "优"],
    ["周三", "16℃", "28℃", "晴", "3 级", "优"],
    ["周四", "16℃", "25℃", "阴", "2 级", "良"],
    ["周五", "15℃", "24℃", "阴", "2 级", "良"],
    ["周六", "15℃", "25℃", "晴", "3 级", "优"],
    ["周日", "14℃", "23℃", "小雨", "3 级", "良"]
]

def temperature(temp_str):
    return float(temp_str.replace("℃", ""))

def wind_level(wind_str):
    return int(wind_str.split(" ")[0])

# (1) 空气质量为优的天数
weather1 = [x for x in lst_weather if x[5] == "优"]
days1 = [x[0] for x in weather1]

# (2) 风力低于3级且最高气温不超过25℃的天数
weather2 = [x for x in lst_weather if wind_level(x[4]) < 3 and temperature(x[2]) <= 25]
days2 = [x[0] for x in weather2]

# (3) 平均气温低于20℃的天数
weather3 = [x for x in lst_weather if (temperature(x[1]) + temperature(x[2])) / 2 < 20]
days3 = [x[0] for x in weather3]

if __name__=="__main__":
    # 输出结果
    print(f"空气质量为优的天数：{len(weather1)}，它们分别是：{', '.join(days1)}")
    print(f"风力低于 3 级且最高气温不超过 25°C 的天数：{len(weather2)}，它们分别是：{', '.join(days2)}")
    print(f"平均气温低于 20°C 的天数：{len(weather3)}，它们分别是：{', '.join(days3)}")
    print("班级： 软工一班")
    print("姓名： 蔡东兴")
    print("学号： 2415304133")



