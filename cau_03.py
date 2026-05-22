total_product = 0
total_box = 0

while True:
    quantity = int(input('Nhập số lượng sản phầm của thùng này: '))
    if quantity < 0:
        print('Số lượng không hợp lệ, bỏ qua thùng này!')
        continue
    elif quantity > 0:
        total_product += quantity
        total_box += 1
    elif quantity == 0:
        print('Đã đếm xong! Kết thúc chương trình!')
        break

print(f'Tổng số thùng hàng hợp lệ là {total_box} thùng')
print(f'Tổng số lượng sản phẩm thu được là {total_product} sản phẩm')