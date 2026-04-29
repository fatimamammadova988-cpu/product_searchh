from database import create_table, insert_sample_data, get_categories, get_brands, delete_product, add_product
from search import search_products, print_results, get_statistics

def show_menu():
    print("\n" + "="*45)
    print("       🛒  MƏHSUL AXTAR SİSTEMİ")
    print("="*45)
    print("  1. Bütün məhsulları göstər")
    print("  2. Kateqoriyaya görə axtar")
    print("  3. Brendə görə axtar")
    print("  4. Qiymət aralığına görə axtar")
    print("  5. Reytinqə görə axtar")
    print("  6. Stokda olan məhsullar")
    print("  7. Açar sözlə axtar")
    print("  8. Çəkiyə görə axtar (max kq)")
    print("  9. Rəngə görə axtar")
    print(" 10. Kombinə axtarış (bütün filtrlər)")
    print(" 11. Statistika")
    print(" 12. Yeni məhsul əlavə et")
    print(" 13. Məhsul sil")
    print("  0. Çıx")
    print("="*45)

def safe_float(prompt_text, allow_empty=True):
    while True:
        val = input(prompt_text).strip()
        if allow_empty and val == "":
            return None
        try:
            return float(val)
        except ValueError:
            print("   ⚠️ Düzgün rəqəm daxil edin!")

def main():
    create_table()
    insert_sample_data()

    print("\n👋 Product Search Sisteminə xoş gəldiniz!")

    while True:
        show_menu()
        choice = input("Seçiminizi edin: ").strip()

        if choice == "0":
            print("\n👋 Görüşənədək!\n")
            break

        elif choice == "1":
            results = search_products()
            print_results(results)

        elif choice == "2":
            cats = get_categories()
            print(f"\nMövcud kateqoriyalar: {', '.join(cats)}")
            cat = input("Kateqoriya: ").strip()
            results = search_products(category=cat)
            print_results(results)

        elif choice == "3":
            brands = get_brands()
            print(f"\nMövcud brendlər: {', '.join(brands)}")
            brand = input("Brend: ").strip()
            results = search_products(brand=brand)
            print_results(results)

        elif choice == "4":
            min_p = safe_float("Min qiymət (boş = hər hansı): ")
            max_p = safe_float("Max qiymət (boş = hər hansı): ")
            results = search_products(min_price=min_p, max_price=max_p)
            print_results(results)

        elif choice == "5":
            min_r = safe_float("Minimum reytinq (0-5): ")
            results = search_products(min_rating=min_r)
            print_results(results)

        elif choice == "6":
            results = search_products(in_stock_only=True)
            print_results(results)

        elif choice == "7":
            kw = input("Açar söz: ").strip()
            results = search_products(keyword=kw)
            print_results(results)

        elif choice == "8":
            max_w = safe_float("Maksimum çəki (kq): ")
            results = search_products(max_weight=max_w)
            print_results(results)

        elif choice == "9":
            color = input("Rəng (məs: qara, ağ, mavi): ").strip()
            results = search_products(color=color)
            print_results(results)

        elif choice == "10":
            print("\n--- Kombinə Axtarış ---")
            cats = get_categories()
            print(f"Kateqoriyalar: {', '.join(cats)}")
            cat   = input("Kateqoriya    : ").strip() or None
            brand = input("Brend         : ").strip() or None
            min_p = safe_float("Min qiymət    : ")
            max_p = safe_float("Max qiymət    : ")
            min_r = safe_float("Min reytinq   : ")
            color = input("Rəng          : ").strip() or None
            max_w = safe_float("Max çəki (kq) : ")
            stok  = input("Yalnız stokda? (h/y): ").strip().lower() == "h"
            kw    = input("Açar söz      : ").strip() or None

            results = search_products(
                category=cat, brand=brand,
                min_price=min_p, max_price=max_p,
                min_rating=min_r, in_stock_only=stok,
                color=color, max_weight=max_w, keyword=kw
            )
            print_results(results)

        elif choice == "11":
            get_statistics()

        elif choice == "12":
            print("\n--- Yeni Məhsul Əlavə Et ---")
            name     = input("Ad         : ").strip()
            category = input("Kateqoriya : ").strip()
            brand    = input("Brend      : ").strip()
            price    = safe_float("Qiymət (₼) : ", allow_empty=False)
            rating   = safe_float("Reytinq (0-5): ", allow_empty=False)
            in_stock = 1 if input("Stokda var? (h/y): ").strip().lower() == "h" else 0
            color    = input("Rəng       : ").strip() or None
            weight   = safe_float("Çəki (kq)  : ")

            new_id = add_product(name, category, brand, price, rating, in_stock, color, weight)
            print(f"\n✅ Məhsul əlavə edildi! ID: {new_id}")

        elif choice == "13":
            pid = input("Silinəcək məhsulun ID-si: ").strip()
            try:
                pid = int(pid)
                if delete_product(pid):
                    print(f"✅ ID={pid} məhsul silindi.")
                else:
                    print(f"❌ ID={pid} tapılmadı.")
            except ValueError:
                print("⚠️ Düzgün ID daxil edin!")

        else:
            print("⚠️ Yanlış seçim, yenidən cəhd edin.")

if __name__ == "__main__":
    main()