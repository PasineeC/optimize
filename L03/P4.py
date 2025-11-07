def krill_consumption(feed, whales):
    total = 0
    for key in feed:
        total += feed[key] * whales.get(key, 0)
    return total

if __name__ == '__main__':
    feeding = {'Humpback whale': 2000, 'Gray whale': 1500, 'Bowhead whale': 2500, 'Blue whale': 3600}
    whales = {'Bowhead whale': 80000} 

    total_consum = krill_consumption(feeding, whales)
    print('Estimate daily consumption: %d kg of krill'%total_consum)