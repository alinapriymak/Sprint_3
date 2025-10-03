import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items
    
    
    # Добавление товара в чек
    def add_item_to_check(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(name)
            self.__number_items += 1


    # Удаление товара из чека
    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -=1


    # Рассчет общей стоимости товаров 
    def check_amount(self):
        total = []
        for item_name in self.__name_items:
            price = self.__item_price[item_name]
            total.append(price)

        total_sum = sum(total)

        if self.__number_items > 10:
            total_sum = total_sum * 0.9  # 10% скидка
        
        return total_sum
    

    # Вычисление НДС для товаров со ставкой 20%
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []

        for item_name in self.__name_items:
            if self.__tax_rate[item_name] == 20:
                twenty_percent_tax.append(item_name)
                total.append(self.__item_price[item_name])

        total_sum_tax_items = sum(total)

        if self.__number_items > 10:
            total_sum_tax_items = total_sum_tax_items * 0.9

        nds = total_sum_tax_items * 0.2
        return nds


    # Вычисление НДС для товаров со ставкой 10%
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []

        for item_name in self.__name_items:
            if self.__tax_rate[item_name] == 10:
                ten_percent_tax.append(item_name)
                total.append(self.__item_price[item_name])

        total_sum_tax_items = sum(total)

        if self.__number_items > 10:
            total_sum_tax_items = total_sum_tax_items * 0.9

        nds = total_sum_tax_items * 0.1
        return nds
    
    # Рассчет общей суммы налогов
    def total_tax(self):
        total_nds = self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()
        return total_nds
    

    # Статический метод для возврата номера телефона покупателя
    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            int(telephone_number)
        except (ValueError, TypeError):
            raise ValueError('Необходимо ввести цифры')

        if len(str(telephone_number)) != 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        
        return f"+7{telephone_number}"
    

    # Дополнительное задание. Метод для возврата даты и времени покупки 
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()

        date = [
            ['часы', lambda x: x.hour],
            ['минуты', lambda x: x.minute],
            ['день', lambda x: x.day],
            ['месяц', lambda x: x.month],
            ['год', lambda x: x.year]
        ]

        for name, lambda_func in date:
            value = lambda_func(now)
            date_and_time.append(f'{name}: {value}')
    
        return date_and_time
    




