# -*- coding: utf-8 -*-
"""
پروژه: مدیریت سفارش مشتری
زبان: پایتون
توضیح: برنامه‌ای ساده با استفاده از مقدمات پایه و توابع که سفارش یک مشتری را مدیریت می‌کند.
"""

import sys

# تنظیم انکودینگ خروجی برای نمایش درست متن فارسی در ترمینال ویندوز
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# ۱) لیست غذاهای موجود (هر غذا یک دیکشنری با نام و قیمت است)
FOODS = [
    {"name": "کباب کوبیده", "price": 250000},
    {"name": "جوجه کباب", "price": 220000},
    {"name": "قورمه سبزی", "price": 180000},
    {"name": "قیمه", "price": 160000},
    {"name": "چلو مرغ", "price": 170000},
    {"name": "پیتزا", "price": 200000},
    {"name": "ساندویچ", "price": 120000},
    {"name": "سالاد", "price": 60000},
]

# لیست سفارش مشتری (در ابتدا خالی است)
order = []


def show_foods():
    """نمایش لیست غذاهای موجود."""
    print("\n--- لیست غذاها ---")
    for i, food in enumerate(FOODS, start=1):
        print(f"{i}. {food['name']} - {food['price']:,} تومان")
    print("-" * 25)


def add_food():
    """۲) افزودن یک غذا به سفارش مشتری."""
    show_foods()
    choice = input("شماره غذایی که می‌خواهید اضافه کنید را وارد کنید: ").strip()

    # بررسی اینکه ورودی یک عدد درست باشد
    if not choice.isdigit():
        print("خطا: لطفاً یک شماره معتبر وارد کنید.")
        return

    index = int(choice) - 1

    # بررسی اینکه شماره در محدوده لیست باشد
    if index < 0 or index >= len(FOODS):
        print("خطا: این شماره در لیست غذاها وجود ندارد.")
        return

    food = FOODS[index]
    order.append(food)
    print(f"'{food['name']}' به سفارش اضافه شد.")


def remove_food():
    """۳) حذف یک غذا از سفارش مشتری."""
    if len(order) == 0:
        print("سفارش شما خالی است و چیزی برای حذف وجود ندارد.")
        return

    show_order()
    choice = input("شماره غذایی که می‌خواهید حذف کنید را وارد کنید: ").strip()

    if not choice.isdigit():
        print("خطا: لطفاً یک شماره معتبر وارد کنید.")
        return

    index = int(choice) - 1
    if index < 0 or index >= len(order):
        print("خطا: این شماره در سفارش شما وجود ندارد.")
        return

    removed = order.pop(index)
    print(f"'{removed['name']}' از سفارش حذف شد.")


def show_order():
    """نمایش سفارش فعلی مشتری همراه با مجموع قیمت."""
    print("\n--- سفارش فعلی مشتری ---")
    if len(order) == 0:
        print("سفارش خالی است.")
    else:
        total = 0
        for i, food in enumerate(order, start=1):
            print(f"{i}. {food['name']} - {food['price']:,} تومان")
            total = total + food["price"]
        print("-" * 25)
        print(f"جمع کل: {total:,} تومان")
    print("-" * 25)


def print_final_order():
    """۴) چاپ نهایی سفارش مشتری."""
    print("\n" + "=" * 30)
    print("       فاکتور نهایی سفارش")
    print("=" * 30)

    if len(order) == 0:
        print("سفارشی ثبت نشده است.")
    else:
        total = 0
        for i, food in enumerate(order, start=1):
            print(f"{i}. {food['name']} - {food['price']:,} تومان")
            total = total + food["price"]
        print("-" * 30)
        print(f"تعداد اقلام: {len(order)}")
        print(f"مبلغ قابل پرداخت: {total:,} تومان")

    print("=" * 30)


def main():
    """حلقه اصلی برنامه که منو را نشان می‌دهد."""
    while True:
        print("\n=== سیستم مدیریت سفارش ===")
        print("1. نمایش لیست غذاها")
        print("2. افزودن غذا به سفارش")
        print("3. حذف غذا از سفارش")
        print("4. نمایش سفارش فعلی")
        print("5. چاپ و پایان سفارش")
        print("0. خروج")

        choice = input("یک گزینه را انتخاب کنید: ").strip()

        if choice == "1":
            show_foods()
        elif choice == "2":
            add_food()
        elif choice == "3":
            remove_food()
        elif choice == "4":
            show_order()
        elif choice == "5":
            print_final_order()
            break
        elif choice == "0":
            print("خروج از برنامه. خدانگهدار!")
            break
        else:
            print("گزینه نامعتبر است. دوباره تلاش کنید.")


# اجرای برنامه
if __name__ == "__main__":
    main()
