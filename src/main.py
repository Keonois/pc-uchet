"""Программа учёта компьютерной техники в организации."""
import database

MENU = """
=== Учёт компьютерной техники ===
1. Добавить устройство
2. Показать список
3. Найти по инвентарному номеру
4. Передать сотруднику
5. Списать
6. Итоги
0. Выход"""


def pechat(ustroistvo):
    """Печатает одно устройство в строку."""
    nomer, vid, model, sotrudnik, cena, status = ustroistvo
    print(f"{nomer:<8} {vid:<16} {model:<22} {sotrudnik:<16} {cena:>10.2f}  {status}")


def dobavit_ustroistvo(baza):
    nomer = input("Инвентарный номер: ").strip()
    vid = input("Вид (ноутбук, монитор...): ").strip()
    model = input("Модель: ").strip()
    sotrudnik = input("Сотрудник: ").strip()
    if not (nomer and vid and model and sotrudnik):
        print("Все поля нужно заполнить.")
        return
    try:
        cena = float(input("Цена, руб.: ").replace(",", "."))
        dobavleno = database.dobavit(baza, nomer, vid, model, sotrudnik, cena)
    except ValueError:
        print("Цена введена неправильно.")
        return
    print("Устройство добавлено." if dobavleno else "Такой номер уже есть.")


def pokazat_spisok(baza):
    ustroistva = database.spisok(baza)
    if not ustroistva:
        print("Список пуст.")
    for ustroistvo in ustroistva:
        pechat(ustroistvo)


def naiti_ustroistvo(baza):
    ustroistvo = database.naiti(baza, input("Инвентарный номер: ").strip())
    if ustroistvo is None:
        print("Устройство не найдено.")
    else:
        pechat(ustroistvo)


def peredat_ustroistvo(baza):
    nomer = input("Инвентарный номер: ").strip()
    sotrudnik = input("Кому передать: ").strip()
    if sotrudnik and database.peredat(baza, nomer, sotrudnik):
        print("Устройство передано.")
    else:
        print("Не получилось: проверьте номер, статус и фамилию.")


def spisat_ustroistvo(baza):
    if database.spisat(baza, input("Инвентарный номер: ").strip()):
        print("Устройство списано.")
    else:
        print("Устройство не найдено или уже списано.")


def pokazat_itogi(baza):
    kolichestvo, stoimost = database.itogi(baza)
    print(f"В работе устройств: {kolichestvo}, общая стоимость: {stoimost:.2f} руб.")


def main():
    baza = database.otkryt_bazu()
    deistviya = {
        "1": dobavit_ustroistvo,
        "2": pokazat_spisok,
        "3": naiti_ustroistvo,
        "4": peredat_ustroistvo,
        "5": spisat_ustroistvo,
        "6": pokazat_itogi,
    }
    while True:
        print(MENU)
        vybor = input("Выберите пункт: ").strip()
        if vybor == "0":
            break
        if vybor in deistviya:
            deistviya[vybor](baza)
        else:
            print("Такого пункта нет.")
    baza.close()


if __name__ == "__main__":
    main()
