suppliers = []


def tinh_ty_le_loi(tong_giao, so_loi):
    return (so_loi / tong_giao) * 100


def xep_hang_uy_tin(ty_le_loi):
    if ty_le_loi <= 1:
        return "Xuất sắc"
    elif 1 <= ty_le_loi < 5:
        return "Đạt chuẩn"
    elif ty_le_loi < 10:
        return "Cảnh báo"
    else:
        return "Rủi ro"


def tim_theo_ma(ma):
    for ncc in suppliers:
        if ncc["ma"] == ma:
            return ncc
    return None


def hien_thi_danh_sach():
    if len(suppliers) == 0:
        print("Danh sách nhà cung cấp đang trống")
        return

    print("\n{:<10} {:<25} {:<20} {:<12} {:<12} {:<12} {:<25}".format(
        "Mã NCC",
        "Tên công ty",
        "Mặt hàng",
        "Tổng giao",
        "SL lỗi",
        "Tỷ lệ %",
        "Hạng uy tín"
    ))

    for ncc in suppliers:
        print("{:<10} {:<25} {:<20} {:<12} {:<12} {:<12.2f} {:<25}".format(
            ncc["ma"],
            ncc["ten"],
            ncc["mat_hang"],
            ncc["tong_giao"],
            ncc["so_loi"],
            ncc["ty_le_loi"],
            ncc["hang"]
        ))


def nhap_so_nguyen_duong(thong_bao):
    while True:
        try:
            value = int(input(thong_bao))
            if value > 0:
                return value
            print("Phải lớn hơn 0")
        except:
            print("Dữ liệu không hợp lệ")


def nhap_so_loi(tong_giao):
    while True:
        try:
            so_loi = int(input("Nhập số lượng hàng lỗi: "))
            if 0 <= so_loi <= tong_giao:
                return so_loi
            print("Số lỗi phải từ 0 đến", tong_giao)
        except:
            print("Dữ liệu không hợp lệ!")


def them_nha_cung_cap():
    ma = input("Nhập mã NCC: ").strip()
    if ma == "":
        print("Mã NCC không được để trống!")
        return
    if tim_theo_ma(ma):
        print("Mã NCC đã tồn tại!")
        return
    ten = input("Nhập tên công ty: ").strip()
    if ten == "":
        print("Tên công ty không được để trống!")
        return
    mat_hang = input("Nhập mặt hàng chính: ").strip()
    if mat_hang == "":
        print("Tên mặt hàng không được để trống!")
        return
    tong_giao = nhap_so_nguyen_duong("Nhập tổng số lượng giao: ")
    so_loi = nhap_so_loi(tong_giao)
    ty_le_loi = tinh_ty_le_loi(tong_giao, so_loi)
    hang = xep_hang_uy_tin(ty_le_loi)

    suppliers.append({
        "ma": ma,
        "ten": ten,
        "mat_hang": mat_hang,
        "tong_giao": tong_giao,
        "so_loi": so_loi,
        "ty_le_loi": ty_le_loi,
        "hang": hang
    })
    print("Thêm nhà cung cấp thành công")


def cap_nhat_nha_cung_cap():
    if len(suppliers) == 0:
        print("Danh sách đang trống")
        return
    ma = input("Nhập mã NCC cần cập nhật: ").strip()
    ncc = tim_theo_ma(ma)
    if ncc is None:
        print("Không tìm thấy nhà cung cấp")
        return

    mat_hang = input("Nhập mặt hàng chính mới: ").strip()
    if mat_hang == "":
        print("Tên mặt hàng không được để trống")
        return

    tong_giao = nhap_so_nguyen_duong("Nhập tổng số lượng đã giao: ")
    so_loi = nhap_so_loi(tong_giao)
    ncc["mat_hang"] = mat_hang
    ncc["tong_giao"] = tong_giao
    ncc["so_loi"] = so_loi
    ncc["ty_le_loi"] = tinh_ty_le_loi(tong_giao, so_loi)
    ncc["hang"] = xep_hang_uy_tin(ncc["ty_le_loi"])

    print("Cập nhật thành công")


def xoa_nha_cung_cap():
    if len(suppliers) == 0:
        print("Danh sách đang trống")
        return

    ma = input("Nhập mã NCC cần xóa: ").strip()

    ncc = tim_theo_ma(ma)

    if ncc is None:
        print("Không tìm thấy nhà cung cấp")
        return

    chon = input("Bạn có chắc muốn xóa nhà cung cấp này khỏi danh mục không? (Y/N): ").upper()

    if chon == "Y":
        suppliers.remove(ncc)
        print("Đã xóa thành công")
    else:
        print("Đã hủy thao tác.")


def tim_kiem_nha_cung_cap():
    if len(suppliers) == 0:
        print("Danh sách đang trống")
        return

    print("\n1. Tìm theo mã")
    print("2. Tìm theo tên")

    lua_chon = input("Chọn: ")

    ket_qua = []

    if lua_chon == "1":
        ma = input("Nhập mã NCC: ").strip()

        ncc = tim_theo_ma(ma)

        if ncc:
            ket_qua.append(ncc)

    elif lua_chon == "2":
        ten = input("Nhập tên công ty: ").lower()

        for ncc in suppliers:
            if ten in ncc["ten"].lower():
                ket_qua.append(ncc)


def thong_ke():
    xuat_sac = 0
    dat_chuan = 0
    canh_bao = 0
    rui_ro = 0

    for ncc in suppliers:
        if ncc["hang"] == "Xuất sắc":
            xuat_sac += 1
        elif ncc["hang"] == "Đạt chuẩn":
            dat_chuan += 1
        elif ncc["hang"] == "Cảnh báo":
            canh_bao += 1
        else:
            rui_ro += 1

    print("\nTHỐNG KÊ NHÀ CUNG CẤP")
    print("Xuất sắc :", xuat_sac)
    print("Đạt chuẩn:", dat_chuan)
    print("Cảnh báo :", canh_bao)
    print("Rủi ro   :", rui_ro)


def menu():
    while True:
        print("1. Hiển thị danh sách")
        print("2. Thêm nhà cung cấp")
        print("3. Cập nhật dữ liệu kiểm hàng")
        print("4. Xóa nhà cung cấp")
        print("5. Tìm kiếm nhà cung cấp")
        print("6. Thống kê chất lượng nguồn cung")
        print("7. Thoát")

        choice = input("Nhập lựa chọn: ")
        if choice == "1":
            hien_thi_danh_sach()
        elif choice == "2":
            them_nha_cung_cap()
        elif choice == "3":
            cap_nhat_nha_cung_cap()
        elif choice == "4":
            xoa_nha_cung_cap()
        elif choice == "5":
            tim_kiem_nha_cung_cap()
        elif choice == "6":
            thong_ke()
        elif choice == "7":
            print("Thoát chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ!")
menu()