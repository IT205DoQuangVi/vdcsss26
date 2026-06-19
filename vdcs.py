from abc import ABC, abstractmethod

class Companion(ABC):
    """Khuôn mẫu trừu tượng cho mọi sinh vật đồng hành."""
    def __init__(self, name, level=1):
        self.name = name
        self.level = level

    @abstractmethod
    def unleash_skill(self):
        pass

    def __add__(self, other):
        if type(self) != type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")
        
        new_name = f"{self.name} {other.name}"
        new_level = self.level + other.level
        
        if isinstance(self, Dragon):
            return Dragon(new_name, self.bonus_atk + other.bonus_atk, 
                          self.bonus_speed + other.bonus_speed, level=new_level)
        elif isinstance(self, Pet):
            return Pet(new_name, self.bonus_atk + other.bonus_atk, level=new_level)
        elif isinstance(self, Mount):
            return Mount(new_name, self.bonus_speed + other.bonus_speed, level=new_level)
        
        raise TypeError("Không thể lai tạo loại sinh vật này!")

class Pet(Companion):
    def __init__(self, name, bonus_atk, **kwargs):
        super().__init__(name, **kwargs)
        self.bonus_atk = bonus_atk

    def unleash_skill(self):
        print(f">> {self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")

class Mount(Companion):
    def __init__(self, name, bonus_speed, **kwargs):
        super().__init__(name, **kwargs)
        self.bonus_speed = bonus_speed

    def unleash_skill(self):
        print(f">> {self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")

class Dragon(Pet, Mount):
    def __init__(self, name, bonus_atk, bonus_speed, **kwargs):
        super().__init__(name=name, bonus_atk=bonus_atk, bonus_speed=bonus_speed, **kwargs)

    def unleash_skill(self):
        print(f">> {self.name} thị uy:")
        Pet.unleash_skill(self)
        Mount.unleash_skill(self)

if __name__ == "__main__":
    print("--- CHỨNG MINH CHỐNG BẪY ---")
    try:
        c = Companion("Lỗi") 
    except TypeError as e:
        print(f"Bẫy 1 (ABC Trap) đã được chặn: {e}")

    p1 = Pet("Sói Trắng", bonus_atk=50)
    p2 = Pet("Sói Đen", bonus_atk=60)
    m1 = Mount("Ngựa", bonus_speed=20)
    d1 = Dragon("Rồng Lửa", bonus_atk=500, bonus_speed=200)

    print("\n--- TEST LAI TẠO ---")
    p3 = p1 + p2
    print(f"Lai tạo thành công: {p3.name} (Cấp: {p3.level}, Atk: {p3.bonus_atk})")

    try:
        p1 + m1 
    except TypeError as e:
        print(f"Bẫy 2 (Operator Trap) đã được chặn: {e}")

    print("\n--- KIỂM TRA ĐA HÌNH ---")
    equipped = [p3, m1, d1]
    for creature in equipped:
        creature.unleash_skill()