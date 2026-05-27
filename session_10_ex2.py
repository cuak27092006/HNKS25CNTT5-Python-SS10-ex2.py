danh_sach_phat = []

while True:
    print("\n===== QUAN LY DANH SACH PHAT =====")
    print("1. Thêm bài hát")
    print("2. Xem danh sách")
    print("3. Xóa bài hát")
    print("4. Sắp xếp / Trích xuất")
    print("5. Thoát")

    lua_chon = input("Chọn: ")

    match lua_chon:

        case "1":
            ten_bai_hat = input("Nhập tên bài hát: ")

            print("1. Thêm cuối")
            print("2. Chèn vị trí")
            kieu = input("Chọn: ")

            match kieu:
                case "1":
                    danh_sach_phat.append(ten_bai_hat)
                    print("Đã thêm thành công  ")
                    print("Tổng số bài hát:", len(danh_sach_phat))

                case "2":

                    vi_tri = input("Nhập vị trí: ")

                    if not vi_tri.isdigit():
                        print("Vị trí không hợp lệ!")
                    else:
                        vi_tri = int(vi_tri)
                        if vi_tri < 0 or vi_tri > len(danh_sach_phat):
                            print("Vị trí không hợp lệ!")
                        else:
                            danh_sach_phat.insert(vi_tri, ten_bai_hat)
                            print("Đã chèn thành công")
                            print(" Tổng số bài hát :", len(danh_sach_phat))

                case _:
                    print("Lựa chọn không hợp lệ!")
                    

        case "2":
            if not danh_sach_phat:
                print("Danh sách phát đang trống!")
            else:
                print("\n--- DANH SACH ---")
                for i in range(len(danh_sach_phat)):
                    print(i + 1, ".", danh_sach_phat[i])

        case "3":
            if not danh_sach_phat:
                print("Danh sách phát đang trống!")
                continue

            print("1. Xóa theo tên")
            print("2. Xóa theo vị trí")
            kieu = input("Chọn: ")

            match kieu:
                case "1":
                    ten = input("Nhập tên bài hát: ")
                    if ten in danh_sach_phat:
                        danh_sach_phat.remove(ten)
                        print("Đã xóa:", ten)
                    else:
                        print("Không tìm thấy bài hát!")

                case "2":
                    vi_tri = input("Nhập vị trí: ")

                    if not vi_tri.isdigit():
                        print("Vị trí không hợp lệ!")
                    else:
                        vi_tri = int(vi_tri)
                        if vi_tri <= 0 or vi_tri > len(danh_sach_phat):
                            print("Vị trí không hợp lệ!")
                        else:
                            bai = danh_sach_phat.pop(vi_tri - 1)
                            print("Đã xóa:", bai)

                case _:
                    print("Lựa chọn không hợp lệ!")


        case "4":
            if not danh_sach_phat:
                print("Danh sách phát đang trống!")
                continue

            print("1. Sắp xếp A-Z")
            print("2. Lấy 3 bài đầu")
            kieu = input("Chọn: ")

            match kieu:
                case "1":
                    danh_sach_phat.sort()
                    print("Đã sắp xếp!")

                case "2":
                    print("\n--- 3 BAI DAU ---")
                    for bai in danh_sach_phat[:3]:
                        print(bai)

                case _:
                    print("Lựa chọn không hợp lệ!")

        case "5":
            print("Cảm ơn bạn đã sử dụng. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")