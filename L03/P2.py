def check_equal(suggest, choose, list, left_increase):
    suggest_value = 0
    choose_value = 0
    for i in range(len(list)):
        if  suggest == list[i]:
            suggest_value = i
        if choose == list[i]:
            choose_value = i
    if (left_increase == True):
        return suggest_value - choose_value 
    return choose_value - suggest_value

def cam_expos(suggest, choose):
    f_list = ['f/1.4','f/2', 'f/2.8', 'f/4', 'f/5.6', 'f/8', 'f/11', 'f/16', 'f/22']
    sh_list = ['1/4', '1/8', '1/15', '1/30', '1/60', '1/125', '1/250', '1/500', '1/1000', '1/2000', '1/4000']
    iso_list = ['100', '200', '400', '800', '1600', '3200']
    f_value = check_equal(suggest[0], choose[0], f_list, True)
    sh_value = check_equal(suggest[1], choose[1], sh_list, True)
    iso_value = check_equal(suggest[2], choose[2], iso_list, False)
    result = f_value + sh_value + iso_value
    return f_value, sh_value, iso_value, result
    

if __name__ == "__main__":
    res = cam_expos(['f/2.8', '1/500', '400'], ['f/5.6', '1/125', '200'])
    print(res)

    res2 = cam_expos(['f/2.8', '1/500', '400'], ['f/1.4', '1/60', '100'])
    print(res2)