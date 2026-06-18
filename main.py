"""
PHÂN TÍCH THIẾT KẾ HỆ THỐNG

1. Equipment là Abstract Base Class.
2. Weapon kế thừa Equipment.
3. MagicMixin là lớp hỗ trợ chứa magic_power.
4. MagicSword kế thừa Weapon và MagicMixin.
5. Polymorphism thông qua calculate_total_damage().
6. Operator Overloading:
   - __gt__ để so sánh sát thương.
   - __add__ để dung hợp vũ khí.
7. Edge Cases:
   - Không thể khởi tạo Equipment.
   - Kiểm tra isinstance trong __gt__ và __add__.
   - MagicSword phải khởi tạo đủ Weapon và MagicMixin.
"""

from abc import ABC, abstractmethod


class Equipment(ABC):
    """Lớp trừu tượng cho mọi trang bị."""

    @abstractmethod
    def calculate_total_damage(self):
        """Tính sát thương tổng."""


class Weapon(Equipment):
    """Vũ khí vật lý."""

    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name.title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + self.upgrade_level * 10

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError(
                "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
            )

        return (
            self.calculate_total_damage()
            > other.calculate_total_damage()
        )

    def __add__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError(
                "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
            )

        new_name = f"Fusion({self.name} + {other.name})"

        new_damage = (
            self.base_damage
            + other.base_damage
        )

        new_level = (
            self.upgrade_level
            + other.upgrade_level
        )

        return Weapon(
            new_name,
            new_damage,
            new_level
        )


class MagicMixin:
    """Mixin hỗ trợ phép thuật."""

    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"{self.name} đang phát sáng ma thuật!")


class MagicSword(Weapon, MagicMixin):
    """Kiếm ma thuật."""

    def __init__(
        self,
        name,
        base_damage,
        upgrade_level,
        magic_power
    ):
        Weapon.__init__(
            self,
            name,
            base_damage,
            upgrade_level
        )

        MagicMixin.__init__(
            self,
            magic_power
        )

    def calculate_total_damage(self):
        return (
            self.base_damage
            + self.upgrade_level * 10
            + self.magic_power
        )


def input_positive_int(message):
    """Nhập số nguyên dương."""

    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Giá trị phải lớn hơn 0!")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def show_inventory(inventory):
    """Hiển thị kho vũ khí."""

    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")

    if not inventory:
        print("Kho vũ khí hiện đang trống.")
        print(
            "Vui lòng rèn vũ khí bằng "
            "Chức năng 2 hoặc Chức năng 3."
        )
        return

    print(
        f"{'STT':<6}"
        f"{'Tên vũ khí':<30}"
        f"{'Loại':<15}"
        f"{'Cấp':<8}"
        f"{'Sát thương tổng'}"
    )

    print("-" * 80)

    for index, item in enumerate(inventory, start=1):

        print(
            f"{index:<6}"
            f"{item.name:<30}"
            f"{type(item).__name__:<15}"
            f"{item.upgrade_level:<8}"
            f"{item.calculate_total_damage()}"
        )


def forge_weapon(inventory):
    """Tạo Weapon."""

    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")

    name = input("Nhập tên vũ khí: ")

    damage = input_positive_int(
        "Nhập sát thương gốc: "
    )

    level = input_positive_int(
        "Nhập cấp cường hóa: "
    )

    weapon = Weapon(
        name,
        damage,
        level
    )

    inventory.append(weapon)

    print("\n>> Rèn vũ khí vật lý thành công!")
    print(f"Tên vũ khí: {weapon.name}")
    print("Loại: Weapon")
    print(
        f"Cấp cường hóa: {weapon.upgrade_level}"
    )
    print(
        f"Sát thương tổng: "
        f"{weapon.calculate_total_damage()}"
    )


def forge_magic_sword(inventory):
    """Tạo MagicSword."""

    print("\n--- RÈN KIẾM MA THUẬT ---")

    name = input(
        "Nhập tên kiếm ma thuật: "
    )

    damage = input_positive_int(
        "Nhập sát thương gốc: "
    )

    level = input_positive_int(
        "Nhập cấp cường hóa: "
    )

    magic = input_positive_int(
        "Nhập sức mạnh phép thuật: "
    )

    sword = MagicSword(
        name,
        damage,
        level,
        magic
    )

    inventory.append(sword)

    print("\n>> Rèn kiếm ma thuật thành công!")
    print(f"Tên vũ khí: {sword.name}")
    print("Loại: MagicSword")
    print(
        f"Cấp cường hóa: {sword.upgrade_level}"
    )
    print(
        f"Sát thương gốc: {sword.base_damage}"
    )
    print(
        f"Sức mạnh phép thuật: {sword.magic_power}"
    )
    print(
        f"Sát thương tổng: "
        f"{sword.calculate_total_damage()}"
    )


def appraise_weapon(inventory):
    """So sánh 2 vũ khí đầu tiên."""

    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")

    if len(inventory) < 2:
        print(
            "Cần ít nhất 2 vũ khí "
            "trong kho để thẩm định!"
        )
        return

    first = inventory[0]
    second = inventory[1]

    print("Vũ khí thứ nhất:")
    print(
        f"{first.name} | "
        f"Loại: {type(first).__name__} | "
        f"Sát thương: "
        f"{first.calculate_total_damage()}"
    )

    print("\nVũ khí thứ hai:")
    print(
        f"{second.name} | "
        f"Loại: {type(second).__name__} | "
        f"Sát thương: "
        f"{second.calculate_total_damage()}"
    )

    if first > second:
        print(
            f"\nKết quả: {first.name} "
            f"mạnh hơn {second.name}."
        )
    elif second > first:
        print(
            f"\nKết quả: {second.name} "
            f"mạnh hơn {first.name}."
        )
    else:
        print(
            "\nKết quả: Hai vũ khí "
            "có sức mạnh ngang nhau."
        )


def fuse_weapon(inventory):
    """Dung hợp 2 vũ khí đầu tiên."""

    print("\n--- DUNG HỢP VŨ KHÍ ---")

    if len(inventory) < 2:
        print(
            "Cần ít nhất 2 vũ khí "
            "trong kho để dung hợp!"
        )
        return

    first = inventory[0]
    second = inventory[1]

    print(
        "Đang dung hợp 2 vũ khí "
        "đầu tiên trong kho..."
    )

    new_weapon = first + second

    inventory.pop(0)
    inventory.pop(0)
    inventory.append(new_weapon)

    print("\n>> Dung hợp vũ khí thành công!")
    print(f"Đã xóa khỏi kho: {first.name}")
    print(f"Đã xóa khỏi kho: {second.name}")
    print(
        f"\nVũ khí mới: {new_weapon.name}"
    )
    print("Loại: Weapon")
    print(
        f"Cấp cường hóa: "
        f"{new_weapon.upgrade_level}"
    )
    print(
        f"Sát thương tổng: "
        f"{new_weapon.calculate_total_damage()}"
    )


def main():
    """Chương trình chính."""

    inventory = []

    while True:

        print(
            "\n===== LÒ RÈN VŨ KHÍ "
            "RIKKEI STUDIOS ====="
        )
        print("1. Xem kho vũ khí")
        print("2. Rèn Vũ khí Vật lý")
        print("3. Rèn Kiếm Ma Thuật")
        print("4. Thẩm định vũ khí")
        print("5. Dung hợp vũ khí")
        print("6. Thoát game")

        choice = input(
            "\nChọn chức năng (1-6): "
        )

        if choice == "1":
            show_inventory(inventory)

        elif choice == "2":
            forge_weapon(inventory)

        elif choice == "3":
            forge_magic_sword(inventory)

        elif choice == "4":
            appraise_weapon(inventory)

        elif choice == "5":
            fuse_weapon(inventory)

        elif choice == "6":
            print(
                "Thoát Lò Rèn. "
                "Hẹn gặp lại Anh hùng!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()