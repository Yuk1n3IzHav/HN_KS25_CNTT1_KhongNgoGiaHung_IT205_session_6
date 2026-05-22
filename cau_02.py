original_password = '123456'
n = 1

while n > 0:
    current_password = input('Vui lòng nhập mật khẩu: ')
    if current_password == original_password:
        print('Đăng nhập thành công!')
        break
    elif n > 3:
            print('Số lần nhập sai vượt quá 3 lần! Tài khoản đã bị khóa!')
            break
    else:
        print('Mật khẩu sai, vui lòng nhập lại!')
        n += 1

    