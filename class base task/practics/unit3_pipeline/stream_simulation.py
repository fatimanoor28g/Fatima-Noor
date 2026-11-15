import time

transactions = [
    {'id': 1, 'amount': 500},
    {'id': 2, 'amount': 2500},
    {'id': 3, 'amount': 150},
    {'id': 4, 'amount': 9000},
]

for event in transactions:
    print('Received:', event)

    if event['amount'] >= 5000:
        print('High value transaction:', event['id'])
    else:
        print('Normal transaction:', event['id'])

    time.sleep(2)
