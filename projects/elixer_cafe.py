"""Object-Oriented Programming Assignment."""
from datetime import date, timedelta

today = date.today()
tomorrow = today + timedelta(days=1)

items = []
item_info = {'Caffe Americano': {'cat': 'coffee',
                                 'price': 4.95,
                                 'cal': 0,
                                 'nuts': False,
                                 'sellby': None},
             'Flat White': {'cat': 'coffee',
                            'price': 5.95,
                            'cal': 80,
                            'nuts': False,
                            'sellby': None},
             'Green Machine': {'cat': 'smoothie',
                               'price': 7.95,
                               'cal': 250,
                               'nuts': False,
                               'sellby': None},
             'Cranberry-Pistachio Scone': {'cat': 'pastry',
                                           'price': 3.50,
                                           'cal': 300,
                                           'nuts': True,
                                           'sellby': tomorrow},
             'Chocolate Chip Scone': {'cat': 'smoothie',
                                      'price': 7.95,
                                      'cal': 250,
                                      'nuts': False,
                                      'sellby': tomorrow}, }


class MenuItem:
    def __init__(self, item_name: str, category: str, price: float, calories: int, has_nuts: bool = False,
                 sell_by: date | None = None):
        self.item_name: str = item_name
        self.category: str = category
        self.price: float = price
        self.calories: int = calories
        self.has_nuts: bool = has_nuts
        self.sell_by: date | None = sell_by

    def print_menu_item(self):
        print(f'~From our exclusive {self.category} collection~')
        print('-' * 50)
        print(f'{self.item_name}')
        print(f'Today\'s special price: ${self.price:0.2f}')
        print(f'Calories: {self.calories}')
        print(f'Contains Nuts: {'YES' if self.has_nuts else 'No'}')
        print(f'Freshness guarantee through: {self.sell_by.strftime("%B %d, %Y") if self.sell_by else 'Eternity'}')
        print('\n')


if __name__ == '__main__':
    for item in item_info:
        item = MenuItem(item, item_info[item]['cat'], item_info[item]['price'], item_info[item]['cal'], item_info[item]['nuts'], item_info[item]['sellby'])
        items.append(item)

    print('\n')
    for item in items:
        item.print_menu_item()
