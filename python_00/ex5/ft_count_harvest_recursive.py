def ft_count_harvest_recursive():
    n = 1
    days = int(input("Days until harvest: "))

    def ft_recursive(n, days):
        if n <= days:
            print("Day", n)
            ft_recursive(n + 1, days)

    ft_recursive(n, days)
    print("Harvest time!")
