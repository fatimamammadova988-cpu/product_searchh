from database import get_connection

def search_products(
    category=None,
    brand=None,
    min_price=None,
    max_price=None,
    min_rating=None,
    in_stock_only=False,
    color=None,
    max_weight=None,
    keyword=None
):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM products WHERE 1=1"
    params = []

    if category:
        query += " AND LOWER(category) = LOWER(%s)"
        params.append(category)

    if brand:
        query += " AND LOWER(brand) = LOWER(%s)"
        params.append(brand)

    if min_price is not None:
        query += " AND price >= %s"
        params.append(min_price)

    if max_price is not None:
        query += " AND price <= %s"
        params.append(max_price)

    if min_rating is not None:
        query += " AND rating >= %s"
        params.append(min_rating)

    if in_stock_only:
        query += " AND in_stock = 1"

    if color:
        query += " AND LOWER(color) = LOWER(%s)"
        params.append(color)

    if max_weight is not None:
        query += " AND weight <= %s"
        params.append(max_weight)

    if keyword:
        query += " AND (LOWER(name) LIKE %s OR LOWER(brand) LIKE %s OR LOWER(category) LIKE %s)"
        kw = f"%{keyword.lower()}%"
        params.extend([kw, kw, kw])

    query += " ORDER BY rating DESC"

    cursor.execute(query, params)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results

def print_results(results):
    if not results:
        print("\n❌ Heç bir məhsul tapılmadı.\n")
        return

    print(f"\n✅ {len(results)} məhsul tapıldı:\n")
    print(f"{'ID':<4} {'Ad':<22} {'Kateq.':<12} {'Brend':<12} "
          f"{'Qiymət':>8} {'Reyt':>5} {'Stok':<8} {'Rəng':<10} {'Çəki':>7}")
    print("-" * 95)

    for row in results:
        stok = "✅ Var" if row["in_stock"] else "❌ Yox"
        weight_str = f"{row['weight']} kq" if row["weight"] else "-"
        print(f"{row['id']:<4} {row['name']:<22} {row['category']:<12} "
              f"{row['brand']:<12} {float(row['price']):>8.0f}₼ "
              f"{float(row['rating']):>5.1f} {stok:<8} {row['color'] or '-':<10} {weight_str:>7}")
    print()

def get_statistics():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total FROM products")
    total = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS cnt FROM products WHERE in_stock = 1")
    in_stock = cursor.fetchone()["cnt"]

    cursor.execute("SELECT MIN(price) AS mn, MAX(price) AS mx, AVG(price) AS avg_p FROM products")
    price_row = cursor.fetchone()

    cursor.execute("SELECT AVG(rating) AS avg_r FROM products")
    avg_rating = cursor.fetchone()["avg_r"]

    cursor.close()
    conn.close()

    print("\n📊 Ümumi Statistika:")
    print(f"   Cəmi məhsul   : {total}")
    print(f"   Stokda olan   : {in_stock}")
    print(f"   Min qiymət    : {float(price_row['mn']):.0f}₼")
    print(f"   Max qiymət    : {float(price_row['mx']):.0f}₼")
    print(f"   Orta qiymət   : {float(price_row['avg_p']):.0f}₼")
    print(f"   Orta reytinq  : {float(avg_rating):.2f} / 5.0\n")