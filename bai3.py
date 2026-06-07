import itertools

teams_list = []
match_schedule = []

def input_teams():
    print("--- NHẬP DANH SÁCH ---")
    teams_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    if teams_input.strip() == "":
        print("Lỗi: Danh sách đội không được để trống!")
        return

    raw_teams = teams_input.split(",")
    cleaned_teams = []
    for team in raw_teams:
        name = team.strip().upper()
        if name != "" and name not in cleaned_teams:
            cleaned_teams.append(name)

    global teams_list
    teams_list = cleaned_teams
    print("Đã ghi nhận", len(teams_list), "đội:", teams_list)

def create_schedule():
    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return

    global match_schedule
    match_schedule = []
    combos = itertools.combinations(teams_list, 2)
    for combo in combos:
        match_schedule.append(combo[0] + " vs " + combo[1])

    for i, match in enumerate(match_schedule, start=1):
        print(str(i) + ".", match)
    print("Tổng số trận đấu:", len(match_schedule), "trận.")

def generate_match_ids():
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    if len(match_schedule) == 0:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    for i, match in enumerate(match_schedule, start=1):
        parts = match.split(" vs ")
        team_a = parts[0]
        team_b = parts[1]

        # Lấy 3 ký tự đầu, nếu ngắn hơn thì padding bằng X
        team_a_code = f"{team_a[:3]:X<3}"
        team_b_code = f"{team_b[:3]:X<3}"

        match_id = f"M{i:02d}-{team_a_code}-{team_b_code}"
        print(f"Trận {i} ({match}) -> ID: {match_id}")

def main():
    while True:
        print("""============= ESPORTS MATCHMAKER =============
1. Nhập danh sách Đội tuyển
2. Tạo lịch thi đấu (Combinations)
3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
4. Đóng hệ thống
==============================================""")
        choice = input("Chọn chức năng (1-4): ")

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
            continue

        choice = int(choice)
        match choice:
            case 1:
                input_teams()
            case 2:
                create_schedule()
            case 3:
                generate_match_ids()
            case 4:
                print("Hệ thống kết thúc. Cảm ơn đã sử dụng!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")

main()
