# báo cáo tồn kho hiện tại - Tính năng 1 
qty_laptop = 0
qty_phone = 0
qty_tablet = 0


while True:
    print("╔══════════════════════════════════════════════════════╗")
    print("║                                                      ║")
    print("║        🏬 HỆ THỐNG QUẢN LÝ KHO CÔNG NGHỆ             ║")
    print("║                                                      ║")
    print("╠══════════════════════════════════════════════════════╣")
    print("║                                                      ║")
    print("║   [1] 📊  Xem báo cáo tồn kho                        ║")
    print("║   [2] 📥  Nhập kho                                   ║")
    print("║   [3] 📤  Xuất kho                                   ║")
    print("║   [4] ⚠️   Cảnh báo tồn kho thấp                     ║")
    print("║   [5] ❌  Thoát chương trình                         ║")
    print("║                                                      ║")
    print("╠══════════════════════════════════════════════════════╣")
    print("║  👉 Vui lòng chọn chức năng từ 1 → 5                 ║")
    print("╚══════════════════════════════════════════════════════╝")
    choice = int(input("Nhập chức năng muốn dùng: "))

    match choice:
        case 1:
            print("----- BÁO CÁO TỒN KHO HIỆN TẠI -----")
            print(f"Laptop - Số lượng: {qty_laptop}")
            print(f"Điện thoại - Số lượng: {qty_phone}")
            print(f"Tablet - Số lượng: {qty_tablet}")
            print(f"-----------------------------------")

            print(f"Laptop ({qty_laptop}): ", end="")
            for i in range(qty_laptop):
                print("*", end="")
            print()

            print(f"Phone ({qty_phone}): ", end="")
            for i in range(qty_phone):
                print("*", end="")
            print()

            print(f"Tablet ({qty_tablet}): ", end="")
            for i in range(qty_tablet):
                print("*", end="")
            print()
        case 2:
            print("╔════════════════════════════════╗")
            print("║         📥 NHẬP KHO            ║")
            print("╠════════════════════════════════╣")
            print("║   [1] 💻 Laptop                ║")
            print("║   [2] 📱 Phone                 ║")
            print("║   [3] 📲 Tablet                ║")
            print("╚════════════════════════════════╝")
        # Kiểm tra chọn sản phẩm hợp lệ
            while True:
                product = input("=> Chọn sản phẩm cần nhập: ")

                if product == '1' or product == '2' or product == '3':
                    break
                else:
                    print("Sản phẩm không hợp lệ, vui lòng nhập lại! ")

            # Kiểm tra số lượng hợp lệ
            while True:
                quantity = input("=> Nhập số lượng muốn thêm: ")

                # Kiểm tra xem chuỗi vừa nhập vào có phải là một chuỗi số hay không
                if quantity.isdigit():
                    quantity = int(quantity)
                    break
                else:
                    print("Số lượng bạn nhập vào không phù hợp, vui lòng nhập lại! ")

            # Xử lý nhập kho
            confirm_input = input("=> Bạn có muốn nhập sản phẩm vào kho? (Nhấn 1 để xác nhận): ")
            if confirm_input == "1":
                match product:
                    case "1":
                        qty_laptop += quantity
                        print(f"\nĐã nhập thành công {quantity} Laptop")
                        print(f"Tồn kho hiện tại: {qty_laptop}")

                    case "2":
                        qty_phone += quantity
                        print(f"\nĐã nhập thành công {quantity} Phone")
                        print(f"Tồn kho hiện tại: {qty_phone}")

                    case "3":
                        qty_tablet += quantity
                        print(f"\nĐã nhập thành công {quantity} Tablet")
                        print(f"Tồn kho hiện tại: {qty_tablet}")
            else:
                print("Nhập kho không thành công!")
        case 3:
            user_choice = int(input("----- CÁC LOẠI HÀNG -----\n    1. Laptop\n    2. Phone\n    3. Tablet\n-------------------------\nNhập loại hàng bạn muốn xuất: "))

            match user_choice:
                case 1:
                    isValid = False
                    while True: 
                        laptop_amount = int(input("Nhập số lượng hàng bạn muốn xuất: "))
                        if laptop_amount < 0:
                            print("Số lượng hàng không hợp lệ")
                            continue
                        elif laptop_amount > qty_laptop:
                            print("Không đủ hàng để xuất")
                            break
                        else:
                            isValid = True
                            break
                    if isValid == True:
                        qty_laptop = qty_laptop - laptop_amount
                        print("Xuất hàng thành công!")
                case 2: 
                    isValid = False
                    while True: 
                        phone_amount = int(input("Nhập số lượng hàng bạn muốn xuất: "))
                        if phone_amount < 0:
                            print("Số lượng hàng không hợp lệ")
                            continue
                        elif phone_amount > qty_phone:
                            print("Không đủ hàng để xuất")
                            break
                        else:
                            isValid = True
                            break

                    if isValid == True:
                        qty_phone = qty_phone - phone_amount
                        print("Xuất hàng thành công!")
                case 3:
                    isValid = False
                    while True: 
                        tablet_amount = int(input("Nhập số lượng hàng bạn muốn xuất: "))
                        if tablet_amount < 0:
                            print("Số lượng hàng không hợp lệ")
                            continue
                        elif tablet_amount > qty_tablet:
                            print("Không đủ hàng để xuất")
                            break
                        else:
                            isValid = True
                            break
                    
                    if isValid == True:
                        qty_tablet = qty_tablet - tablet_amount
                        print("Xuất hàng thành công!")
                case _:
                    print("Loại hàng bạn chọn không hợp lệ!")
        case 4:
            if(qty_laptop < 10):
                print(f"[CẢNH BÁO] Mặt hàng laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm)")
            if(qty_phone < 10):
                print(f"[CẢNH BÁO] Mặt hàng phone sắp hết (Chỉ còn {qty_phone} sản phẩm)")
            if(qty_tablet < 10):
                print(f"[CẢNH BÁO] Mặt hàng tablet sắp hết (Chỉ còn {qty_tablet} sản phẩm)")
        case 5:
            print("Cảm ơn bạn đã sử dụng !")
            break
