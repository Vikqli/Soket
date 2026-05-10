#Проверим работает ли эта хрень, ничего умнее не придумал
import sys

def check_python():
    try:
        assert 2 + 2 == 4, "Математика сломалась"
        assert "Python" in "Python is awesome", "Странные строки"
        assert [1, 2, 3][0] == 1, "Списки чокнулись"

        print("Робит")

    except AssertionError as e:
        print(f"Ошибка: {e}")
    except Exception as e:
        print(f"Ерунда какая-то: {e}")

check_python()