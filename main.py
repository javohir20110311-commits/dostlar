class Foydalanuvchi:
    def __init__(self, ism):
        self.ism = ism
        self.dostlar = set()  # Do'stlarni saqlash uchun to'plam (set)

    def dost_qoshish(self, boshqa_foydalanuvchi):
        if boshqa_foydalanuvchi == self:
            print("O'zingizni do'stlar ro'yxatiga qo'sha olmaysiz!")
        elif boshqa_foydalanuvchi in self.dostlar:
            print(f"{boshqa_foydalanuvchi.ism} allaqachon do'stlaringiz ro'yxatida bor.")
        else:
            self.dostlar.add(boshqa_foydalanuvchi)
            boshqa_foydalanuvchi.dostlar.add(self)
            print(f"{self.ism} va {boshqa_foydalanuvchi.ism} endi do'st!")

    def dost_ochirish(self, boshqa_foydalanuvchi):
        if boshqa_foydalanuvchi in self.dostlar:
            self.dostlar.remove(boshqa_foydalanuvchi)
            boshqa_foydalanuvchi.dostlar.remove(self)
            print(f"{boshqa_foydalanuvchi.ism} {self.ism}ning do'stlar ro'yxatidan o'chirildi.")
        else:
            print(f"{boshqa_foydalanuvchi.ism} sizning do'stingiz emas.")

    def dostlarni_korish(self):
        if not self.dostlar:
            print(f"{self.ism}ning hali do'stlari yo'q.")
        else:
            ismlar = [d.ism for d in self.dostlar]
            print(f"{self.ism}ning do'stlari: {', '.join(ismlar)}")

    def umumiy_dostlar(self, boshqa_foydalanuvchi):
        # Set kesishmasi (&) orqali umumiy do'stlarni topish
        umumiy = self.dostlar & boshqa_foydalanuvchi.dostlar
        if not umumiy:
            print(f"{self.ism} va {boshqa_foydalanuvchi.ism}da umumiy do'stlar yo'q.")
        else:
            ismlar = [d.ism for d in umumiy]
            print(f"{self.ism} va {boshqa_foydalanuvchi.ism}ning umumiy do'stlari: {', '.join(ismlar)}")


# --- ASOSIY DASTUR (KONSOL MENYUSI) ---
def main():
    foydalanuvchilar = {}

    while True:
        print("\n--- IJTIMOIY TARMOQ ---")
        print("1. Yangi foydalanuvchi yaratish")
        print("2. Do'st qo'shish")
        print("3. Do'stni o'chirish")
        print("4. Do'stlar ro'yxatini ko'rish")
        print("5. Umumiy do'stlarni topish")
        print("6. Chiqish")

        tanlov = input("Tanlovingizni kiriting (1-6): ")

        if tanlov == "1":
            ism = input("Foydalanuvchi ismini kiriting: ").strip()
            if ism in foydalanuvchilar:
                print("Bunday foydalanuvchi allaqachon mavjud!")
            elif ism == "":
                print("Ism bo'sh bo'lishi mumkin emas!")
            else:
                foydalanuvchilar[ism] = Foydalanuvchi(ism)
                print(f"Foydalanuvchi '{ism}' yaratildi.")

        elif tanlov == "2":
            ism1 = input("1-foydalanuvchi ismi: ").strip()
            ism2 = input("2-foydalanuvchi ismi: ").strip()
            if ism1 in foydalanuvchilar and ism2 in foydalanuvchilar:
                foydalanuvchilar[ism1].dost_qoshish(foydalanuvchilar[ism2])
            else:
                print("Foydalanuvchilardan biri topilmadi!")

        elif tanlov == "3":
            ism1 = input("1-foydalanuvchi ismi: ").strip()
            ism2 = input("O'chiriladigan do'st ismi: ").strip()
            if ism1 in foydalanuvchilar and ism2 in foydalanuvchilar:
                foydalanuvchilar[ism1].dost_ochirish(foydalanuvchilar[ism2])
            else:
                print("Foydalanuvchilardan biri topilmadi!")

        elif tanlov == "4":
            ism = input("Qaysi foydalanuvchining do'stlarini ko'rasiz?: ").strip()
            if ism in foydalanuvchilar:
                foydalanuvchilar[ism].dostlarni_korish()
            else:
                print("Bunday foydalanuvchi topilmadi!")

        elif tanlov == "5":
            ism1 = input("1-foydalanuvchi ismi: ").strip()
            ism2 = input("2-foydalanuvchi ismi: ").strip()
            if ism1 in foydalanuvchilar and ism2 in foydalanuvchilar:
                foydalanuvchilar[ism1].umumiy_dostlar(foydalanuvchilar[ism2])
            else:
                print("Foydalanuvchilardan biri topilmadi!")

        elif tanlov == "6":
            print("Dastur yakunlandi.")
            break

        else:
            print("Noto'g'ri tanlov! Iltimos, 1 dan 6 gacha raqam kiriting.")


if __name__ == "__main__":
    main()
