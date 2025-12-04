import pdfplumber
import sqlite3

pdf_path = "simatic-st70-complete-english-2025_1.pdf"
DB_FILE = "sistema_orcamentos.db"

def extract_products_to_db():
    with pdfplumber.open(pdf_path) as pdf:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()

        for page in pdf.pages:
            text = page.extract_text()
            lines = text.split("\n")

            for line in lines:
                # Assuming the product details are separated by a consistent delimiter (e.g., commas or tabs)
                details = [item.strip() for item in line.split(",")]
                if len(details) >= 6:  # Ensure there are enough fields
                    produto, fabricante, modelo, numero_serie, opcionais, preco_base = details[:6]
                    try:
                        preco_base = float(preco_base)
                    except ValueError:
                        continue  # Skip lines where price is not valid

                    c.execute("INSERT INTO produtos (produto, fabricante, modelo, numero_serie, opcionais, preco_base) VALUES (?, ?, ?, ?, ?, ?)",
                              (produto, fabricante, modelo, numero_serie, opcionais, preco_base))

        conn.commit()
        conn.close()

if __name__ == "__main__":
    extract_products_to_db()
