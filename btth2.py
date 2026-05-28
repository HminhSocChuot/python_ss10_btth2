playlist = []
while True:
    print("\n========== MENU QUAN LY DANH SACH PHAT ==========")
    print("1. Them bai hat vao danh sach phat")
    print("2. Xem danh sach phat")
    print("3. Xoa bai hat khoi danh sach")
    print("4. Sap xep va trich xuat danh sach")
    print("5. Thoat chuong trinh")
    choice = input("\nNhap lua chon cua ban: ").strip()

    if not choice.isdigit():
        print("Lua chon khong hop le, vui long nhap so nguyen")
        continue

    choice = int(choice)
    if choice == 1:
        print("\n--- THEM BAI HAT ---")
        print("1. Them vao cuoi danh sach")
        print("2. Chen vao vi tri cu the")

        sub_choice = input("Nhap lua chon: ").strip()

        if not sub_choice.isdigit():
            print("Lua chon khong hop le, vui long nhap so nguyen")
            continue

        sub_choice = int(sub_choice)
        if sub_choice == 1:
            song_name = input("Nhap ten bai hat: ").strip()

            playlist.append(song_name)

            print("Them bai hat thanh cong!")
            print("So luong bai hat hien tai:", len(playlist))
        elif sub_choice == 2:
            try:
                index = int(input("Nhap vi tri can chen: "))

                if index < 0 or index > len(playlist):
                    print("Vi tri khong hop le.")
                    continue

            except:
                print("Lua chon khong hop le, vui long nhap so nguyen")
                continue

            song_name = input("Nhap ten bai hat: ").strip()

            playlist.insert(index, song_name)

            print("Chen bai hat thanh cong!")
            print("So luong bai hat hien tai:", len(playlist))

        else:
            print("Lua chon khong hop le!")
    elif choice == 2:
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        print("\n--- DANH SACH PHAT ---")

        for i in range(len(playlist)):
            print(f"{i + 1}. {playlist[i]}")
    elif choice == 3:
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        print("\n--- XOA BAI HAT ---")
        print("1. Xoa theo ten bai hat")
        print("2. Xoa theo so thu tu")

        sub_choice = input("Nhap lua chon: ").strip()

        if not sub_choice.isdigit():
            print("Lua chon khong hop le, vui long nhap so nguyen")
            continue

        sub_choice = int(sub_choice)
        if sub_choice == 1:
            song_name = input("Nhap ten bai hat can xoa: ").strip()

            if song_name in playlist:
                playlist.remove(song_name)
                print(f"Da xoa bai hat {song_name} khoi danh sach")
            else:
                print("Khong tim thay bai hat trong danh sach phat.")

        elif sub_choice == 2:
            try:
                index = int(input("Nhap so thu tu can xoa: "))

                if index <= 0 or index > len(playlist):
                    print("Vi tri khong hop le.")
                    continue

            except:
                print("Lua chon khong hop le, vui long nhap so nguyen")
                continue

            removed_song = playlist.pop(index - 1)

            print(f"Da xoa bai hat {removed_song} khoi danh sach")

        else:
            print("Lua chon khong hop le!")
    elif choice == 4:
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        print("\n--- SAP XEP VA TRICH XUAT DANH SACH ---")
        print("1. Sap xep danh sach phat theo bang chu cai A-Z")
        print("2. Hien thi 3 bai hat dau tien")

        sub_choice = input("Nhap lua chon: ").strip()

        if not sub_choice.isdigit():
            print("Lua chon khong hop le, vui long nhap so nguyen")
            continue

        sub_choice = int(sub_choice)
        if sub_choice == 1:
            playlist.sort()

            print("\nDanh sach sau khi sap xep:")

            for i in range(len(playlist)):
                print(f"{i + 1}. {playlist[i]}")
        elif sub_choice == 2:
            print("\n--- 3 BAI HAT DAU TIEN ---")

            first_three = playlist[:3]

            for i in range(len(first_three)):
                print(f"{i + 1}. {first_three[i]}")

        else:
            print("Lua chon khong hop le!")
    elif choice == 5:
        print("Cam on ban da su dung dich vu. Tam biet!")
        break

    else:
        print("Lua chon khong hop le!")