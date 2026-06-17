# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
    
# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Lỗi 1: Bỏ quên hàm super()
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor
    def __gt__(self, orther):
        if not isinstance(orther, Warrior):
            raise NotImplementedError("Lỗi object không phù hợp để so sánh !")
        return self.get_total_power() > orther.get_total_power()
    
# --- KỊCH BẢN MATCHMAKING LỖI ---
# Tạo 2 đối tượng chiến binh
w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 190

# In thông báo xuất trận
print(f"Chiến binh {w1.name} xuất trận!")

# So sánh sức mạnh bằng toán tử >
try:
    if w1.__gt__(w2):
        print(f"{w1.name} mạnh hơn {w2.name}!")
    else:
        print(f"{w2.name} mạnh hơn hoặc hòa!")
except NotImplementedError as error:
    print(error)
""" 
    PHÂN TÍCH LỖI:
        print(f"Chiến binh {w1.name}...") VĂNG LỖI AttributeError
    => VÌ LẬP TRÌNH VIÊN MẶC DÙ ĐẶT THAM SỐ VỚI  CÁC BIẾN NHƯNG ĐÂY LÀ NGƯỜI CHIẾN BINH
    ĐƯỢC KẾ THỪA CHỨ LỚP CHA  NHƯNG LẠI KHÔNG SỬ DỤNG SUPER()  ĐỂ CÓ THỂ LẤY KHỞI TẠO CỦA 
    LỚP CHA
    2. NẾU KHÔNG DÙNG SUPER().__INIT__ THÌ TA SẼ CÓ CÁCH KHÁC LÀ KHỞI TẠO 1 NHÂN VẬT KHÁC TỪ LỚP 
    NHÂN VẬT
    def __init__(self, name, hp, attack_power, bonus_armor):
        self.bonus_armor = bonus_armor
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
    
    3. CHẠY RA LỖI (Exception) LÀ KHÔNG HIỂU SO SÁNH 2 OBJECT NÀY
    LÀ SO SÁNH VỚI CÁI GÌ VÀ THỨ GÌ ?
    
    4/ ĐỂ DẤU > HOẠT ĐỘNG VÀ SO SÁNH 2 CHIẾN BINH DỰA VÀO HÀM Gget_total_power 
    VỚI DUNDER METHOD LÀ __GT__
    
    SỬA
"""