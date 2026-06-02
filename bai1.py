

while True:
            print('\n=== HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK ===')
            print('1. Nhập và phân tích thông tin video')
            print('2. Chuẩn hóa tên tài khoản TikTok')
            print('3. Kiểm tra hashtag hợp lệ')
            print('4. Tìm kiếm và thay thế từ khóa trong mô tả video')
            print('5. Thoát chương trình')

            choice_raw = input('Chọn (1-5): ').strip()
            try:
                choice = int(choice_raw)
            except ValueError:
                print('Lựa chọn không hợp lệ, hãy nhập số từ 1 đến 5.')
                continue
            if choice < 1 or choice > 5:
                print('Lựa chọn ngoài phạm vi, hãy nhập số từ 1 đến 5.')
                continue

            if choice == 1:
                account = input('Nhập tên tài khoản người đăng video: ')
                if account.strip() == '':
                    print('Tên tài khoản không được rỗng')
                    continue
                title = input('Nhập tiêu đề video: ')
                description = input('Nhập mô tả video: ')
                if description.strip() == '':
                    print('Mô tả video không được rỗng')
                hashtags_raw = input('Danh sách hashtag (cách nhau bởi dấu phẩy): ')
                hashtags = []
                parts = hashtags_raw.split(',')
                for h in parts:
                    h_stripped = h.strip()
                    if h_stripped != '':
                        hashtags.append(h_stripped)

                current_video = {
                    'account': account.strip(),
                    'title': title.strip(),
                    'description': description.strip(),
                    'hashtags': hashtags,
                }

                print('\n--- Báo cáo thống kê cho video vừa nhập ---')
                print('- Tên tài khoản:', current_video['account'])
                print('- Tiêu đề (chuẩn hoá):', current_video['title'].title())
                print('- Mô tả (đã loại bỏ khoảng trắng):', current_video['description'])
                if current_video['description'].strip() != '':
                    s = current_video['description'].strip()
                    desc_len = len(s)
                    desc_words = len(s.split()) if s else 0
                    print('- Độ dài mô tả:', desc_len)
                    print('- Số lượng từ trong mô tả:', desc_words)
                    print('- Mô tả toàn chữ thường:', s.lower())
                    print('- Mô tả toàn chữ hoa:', s.upper())
                else:
                    print('- Không có thống kê mô tả vì mô tả rỗng')

                print('- Danh sách hashtag (chuẩn hoá khoảng trắng):', current_video['hashtags'])
                print('- Số lượng hashtag:', len(current_video['hashtags']))

            elif choice == 2:
                name = input('Nhập tên tài khoản cần chuẩn hóa: ')
                if name.strip() == '':
                    print('Tên tài khoản không được rỗng')
                    continue
                s = name.strip()
                if not s.startswith('@'):
                    s = '@' + s
                normalized = s.lower()
                print('Tên tài khoản ban đầu:', name)
                print('Tên tài khoản sau khi được chuẩn hoá:', normalized)

            elif choice == 3:
                if current_video is None:
                    print('Chưa có video nào; vui lòng dùng chức năng 1 để nhập video trước.')
                    continue
                tag = input('Nhập một hashtag để kiểm tra: ')
                if tag is None or tag.strip() == '':
                    print('Hashtag không hợp lệ: Hashtag rỗng')
                    continue
                t = tag.strip()
                if ' ' in t:
                    print('Hashtag không hợp lệ: Hashtag không được chứa khoảng trắng')
                    continue
                if not t.startswith('#'):
                    print('Hashtag không hợp lệ: Hashtag phải bắt đầu bằng ký tự #')
                    continue
                if len(t) < 2:
                    print('Hashtag không hợp lệ: Hashtag phải có ít nhất 2 ký tự')
                    continue
                body = t[1:]
                valid_body = True
                for ch in body:
                    if not (('a' <= ch <= 'z') or ('A' <= ch <= 'Z') or ('0' <= ch <= '9') or ch == '_'):
                        valid_body = False
                        break
                if not valid_body:
                    print('Hashtag không hợp lệ: Hashtag chỉ được chứa chữ, số hoặc dấu gạch dưới')
                    continue
                print('Hashtag hợp lệ')
                if t not in current_video['hashtags']:
                    current_video['hashtags'].append(t)
                print('Danh sách hashtag hiện tại:', current_video['hashtags'])

            elif choice == 4:
                if current_video is None:
                    print('Chưa có video nào; vui lòng dùng chức năng 1 để nhập video trước.')
                    continue
                if current_video['description'].strip() == '':
                    print('Mô tả video không được rỗng')
                    continue
                find = input('Nhập từ khóa cần tìm: ')
                replace = input('Nhập từ khóa thay thế: ')
                if find == '':
                    print('Từ khóa tìm kiếm rỗng; thao tác hủy.')
                    continue
                count = current_video['description'].count(find)
                if count == 0:
                    print('Không tìm thấy từ khóa cần tìm trong mô tả.')
                else:
                    current_video['description'] = current_video['description'].replace(find, replace)
                    print('Mô tả sau khi thay thế:')
                    print(current_video['description'])
                    print('Số lần từ khóa được thay thế:', count)

            elif choice == 5:
                print('Thoát chương trình')
                break