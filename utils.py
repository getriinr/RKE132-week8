my_list = ['ice cream stick  \n', 'carrot  \n', 'pink umbrella  \n', 'pumpkin spice latte cup  \n', 'flip-flop\n', 'plastic fork \n', 'banana']

def clean_my_list(my_list):

    clean_list = []

    for element in my_list:
        clean_element = element.strip()
        clean_list.append(clean_element)

    return clean_list