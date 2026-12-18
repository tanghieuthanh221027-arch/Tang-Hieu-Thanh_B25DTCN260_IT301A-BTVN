from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


SIZES = (20000, 40000, 80000)


def show_menu():
    print("===== VOLTGO - QUẢN LÝ TRẠM SẠC =====")
    print("1. Xe đến trạm")
    print("2. Gọi xe vào trụ sạc")
    print("3. Xe rời hàng chờ")
    print("4. Xem hàng chờ")
    print("5. Đặt lịch sạc")
    print("6. Huỷ lịch sạc")
    print("7. Hoàn tác lịch")
    print("8. Làm lại lịch")
    print("9. Tính tiền sạc")
    print("10. Đo hiệu năng")
    print("0. Thoát")


def hien_thi_ds(ds):
    if not ds :
        return "trống"

    return ", ".join(ds)


def main():
    tram = TramSac()
    lich = LichSac()

    show_menu()

    while True :
        choice = input("Chọn chức năng (0-10): ").strip()

        try :
            # 1. Xe đến trạm
            if choice == "1" :
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")

                loai_hang, bien_so = tram.xe_den(bien_so, pin)

                if loai_hang == "uu_tien" :
                    print(f"Đã xếp {bien_so} vào hàng ưu tiên.")
                else :
                    print(f"Đã xếp {bien_so} vào hàng thường.")

            # 2. Gọi xe vào trụ sạc
            elif choice == "2" :
                bien_so = tram.goi_xe()

                if bien_so is None :
                    print("Không có xe đang chờ.")
                else :
                    print(f"Mời xe {bien_so} vào trụ sạc.")

            # 3. Xe rời hàng chờ
            elif choice == "3" :
                bien_so = input("Biển số: ")
                bien_so = chuan_hoa_bien_so(bien_so)

                if tram.roi_hang(bien_so) :
                    print(f"Xe {bien_so} đã rời hàng chờ.")
                else :
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")

            # 4. Xem hàng chờ
            elif choice == "4" :
                so_uu_tien, so_thuong = tram.so_xe_cho()

                ds_uu_tien = tram.hang_uu_tien.to_list()
                ds_thuong = tram.hang_thuong.to_list()

                print(f"Ưu tiên ({so_uu_tien}): {hien_thi_ds(ds_uu_tien)}")
                print(f"Thường ({so_thuong}): {hien_thi_ds(ds_thuong)}")
                print(f"Vừa gọi: {hien_thi_ds(tram.gan_day)}")

            # 5. Đặt lịch sạc
            elif choice == "5" :
                bien_so = input("Biển số: ")
                bien_so = chuan_hoa_bien_so(bien_so)

                lich.dat_lich(bien_so)

                print(f"Đã đặt lịch cho {bien_so}.")
                print(f"Lịch sạc: {hien_thi_ds(lich.ds_lich)}")

            # 6. Huỷ lịch sạc
            elif choice == "6" :
                bien_so = input("Biển số: ")
                bien_so = chuan_hoa_bien_so(bien_so)

                if lich.huy_lich(bien_so) :
                    print(f"Đã huỷ lịch của {bien_so}.")
                else :
                    print("Lỗi: Không có lịch của xe này")

                print(f"Lịch sạc: {hien_thi_ds(lich.ds_lich)}")

            # 7. Hoàn tác lịch
            elif choice == "7" :
                bien_so = lich.hoan_tac()

                if bien_so is None :
                    print("Không có thao tác để hoàn tác.")
                else :
                    print(f"Đã hoàn tác thao tác của {bien_so}.")

                print(f"Lịch sạc: {hien_thi_ds(lich.ds_lich)}")

            # 8. Làm lại lịch
            elif choice == "8" :
                bien_so = lich.lam_lai()

                if bien_so is None :
                    print("Không có thao tác để làm lại.")
                else :
                    print(f"Đã làm lại thao tác của {bien_so}.")

                print(f"Lịch sạc: {hien_thi_ds(lich.ds_lich)}")

            # 9. Tính tiền sạc
            elif choice == "9" :
                kwh_text = input("Số kWh: ")

                try :
                    kwh = int(kwh_text)
                except ValueError :
                    raise ValueError(
                        "Số kWh phải là số nguyên từ 1 đến 200"
                    )

                if not 1 <= kwh <= 200 :
                    raise ValueError(
                        "Số kWh phải là số nguyên từ 1 đến 200"
                    )

                tien = tien_sac(kwh)

                print(
                    f"Tiền sạc {kwh} kWh: "
                    f"{dinh_dang_tien(tien)}"
                )

            # 10. Đo hiệu năng
            elif choice == "10" :
                result = do_goi_het(SIZES)

                print(
                    "n | list.pop(0) (ms) | "
                    "LinkedQueue (ms) | deque (ms)"
                )

                for n, ms_list, ms_linked, ms_deque in result :
                    print(
                        f"{n} | {ms_list:.1f} | "
                        f"{ms_linked:.1f} | {ms_deque:.1f}"
                    )

            # 0. Thoát chương trình
            elif choice == "0" :
                print("Tạm biệt!")
                break

            # Lựa chọn không hợp lệ
            else :
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 0 đến 10."
                )

        except ValueError as e :
            print(f"Lỗi: {e}")

        print()


if __name__ == "__main__" :
    main()
