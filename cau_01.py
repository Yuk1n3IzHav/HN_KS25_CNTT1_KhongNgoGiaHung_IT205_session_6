print('---- GIỎ HÀNG ----')
price = int(input('Nhập đơn giá của sản phẩm: '))
quantity = int(input('Nhập số lượng của sản phầm: '))

total = price * quantity

if price < 0 or quantity < 0:
    print('Đơn giá hoặc số lượng không hợp lệ')
    exit()
else:
    if total >= 1000000:
        total = total * 0.9

print(f'Tổng tiền phải trả là: {total}')