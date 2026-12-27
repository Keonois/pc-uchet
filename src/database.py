"""Работа с базой данных учёта компьютерной техники."""
import sqlite3

V_RABOTE = "в работе"
SPISANO = "списано"


def otkryt_bazu(imya_faila="technika.db"):
    """Открывает базу и создаёт таблицу, если её ещё нет."""
    baza = sqlite3.connect(imya_faila)
    baza.execute(
        """CREATE TABLE IF NOT EXISTS technika (
               inv_nomer TEXT PRIMARY KEY,
               vid       TEXT NOT NULL,
               model     TEXT NOT NULL,
               sotrudnik TEXT NOT NULL,
               cena      REAL NOT NULL,
               status    TEXT NOT NULL
           )"""
    )
    baza.commit()
    return baza


def dobavit(baza, inv_nomer, vid, model, sotrudnik, cena):
    """Добавляет устройство. Возвращает False, если номер уже занят."""
    if cena < 0:
        raise ValueError("Цена не может быть отрицательной")
    if naiti(baza, inv_nomer) is not None:
        return False
    baza.execute(
        "INSERT INTO technika VALUES (?, ?, ?, ?, ?, ?)",
        (inv_nomer, vid, model, sotrudnik, cena, V_RABOTE),
    )
    baza.commit()
    return True


def spisok(baza):
    """Возвращает все устройства по порядку инвентарных номеров."""
    return baza.execute("SELECT * FROM technika ORDER BY inv_nomer").fetchall()


def naiti(baza, inv_nomer):
    """Возвращает одно устройство или None."""
    return baza.execute(
        "SELECT * FROM technika WHERE inv_nomer = ?", (inv_nomer,)
    ).fetchone()


def peredat(baza, inv_nomer, sotrudnik):
    """Закрепляет устройство за другим сотрудником."""
    rezultat = baza.execute(
        "UPDATE technika SET sotrudnik = ? WHERE inv_nomer = ? AND status = ?",
        (sotrudnik, inv_nomer, V_RABOTE),
    )
    baza.commit()
    return rezultat.rowcount == 1


def spisat(baza, inv_nomer):
    """Меняет статус на «списано». Сама запись остаётся в базе."""
    rezultat = baza.execute(
        "UPDATE technika SET status = ? WHERE inv_nomer = ? AND status = ?",
        (SPISANO, inv_nomer, V_RABOTE),
    )
    baza.commit()
    return rezultat.rowcount == 1


def itogi(baza):
    """Возвращает количество и стоимость техники, которая в работе."""
    return baza.execute(
        "SELECT COUNT(*), COALESCE(SUM(cena), 0) FROM technika WHERE status = ?",
        (V_RABOTE,),
    ).fetchone()
