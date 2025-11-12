
import sys
import requests
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton,
    QTextEdit, QHBoxLayout, QMessageBox, QComboBox
)

BASE = "https://world.openfoodfacts.org"
HEADERS = {
    "User-Agent": "Darcons-Trade-CalorieFetcher/1.0 (+https://darcons-trade.example)"
}


def get_product_by_barcode(barcode: str, fields=None, lang="ru", country="ru") -> dict:
    if fields is None:
        fields = "code,product_name,nutriments,brands,quantity,serving_size,language,lang,lc"
    url = f"{BASE}/api/v2/product/{barcode}"
    params = {"fields": fields, "lc": lang, "cc": country}
    r = requests.get(url, headers=HEADERS, params=params, timeout=20)
    r.raise_for_status()
    return r.json()

def search_products(query: str, page_size=5, fields=None, lang="ru", country="ru") -> dict:                # продукты по тексту

    if fields is None:
        fields = "code,product_name,brands,nutriments,quantity,serving_size,ecoscore_grade"

    url = f"{BASE}/api/v2/search"
    params = {
        "search_terms": query,
        "fields": fields,
        "page_size": page_size,
        "lc": lang,
        "cc": country,
    }

    r = requests.get(url, headers=HEADERS, params=params, timeout=20)
    r.raise_for_status()
    return r.json()

def extract_kcal(nutriments: dict) -> dict:
    get = nutriments.get
    data = {
        "kcal_100g": get("energy-kcal_100g") or get("energy-kcal_value"),
        "protein_100g": get("proteins_100g"),
        "fat_100g": get("fat_100g"),
        "carbs_100g": get("carbohydrates_100g"),
        "kcal_serving": get("energy-kcal_serving"),
        "protein_serving": get("proteins_serving"),
        "fat_serving": get("fat_serving"),
        "carbs_serving": get("carbohydrates_serving"),
    }
    return {k: v for k, v in data.items() if v is not None}


class CalorieFetcher(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calorie Fetcher")
        self.setGeometry(300, 300, 700, 450)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()


        search_layout = QHBoxLayout()                                               # одна строка поиска + выбор режима
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Введите штрихкод")
        self.search_mode = QComboBox()
        self.search_mode.addItems(["По штрихкоду", "По названию (не работает)"])
        self.search_btn = QPushButton("Поиск")
        self.search_btn.clicked.connect(self.perform_search)
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_mode)
        search_layout.addWidget(self.search_btn)

        layout.addLayout(search_layout)


        self.warning_label = QLabel()                                                   # табличка-предупреждение
        self.warning_label.setStyleSheet("color: red; font-weight: bold;")
        self.warning_label.setText(" Поиск по названию пока не работает! Используйте штрихкод")
        layout.addWidget(self.warning_label)


        self.results_area = QTextEdit()                                   # результат
        self.results_area.setReadOnly(True)
        layout.addWidget(QLabel("Результаты:"))
        layout.addWidget(self.results_area)

        self.setLayout(layout)

    def perform_search(self):
        query = self.search_input.text().strip()
        if not query:
            QMessageBox.warning(self, "Ошибка", "Введите штрихкод для поиска!")
            return

        mode = self.search_mode.currentText()
        if mode != "По штрихкоду":
            QMessageBox.information(
                self,
                "Информация",
                "Поиск по названию пока не работает.\nИспользуйте штрихкод."
            )
            return

        try:
            res = get_product_by_barcode(query)
            product = res.get("product")
            if not product:
                self.results_area.setHtml("<i>Продукт не найден</i>")
                return
            self.results_area.setHtml(self.format_product_info(product))
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))

    @staticmethod
    def format_product_info(product):
        nutriments = extract_kcal(product.get("nutriments", {}))

        html = f"<h2>{product.get('product_name', 'Не указано')}</h2>"
        html += f"<p><b>Бренд:</b> {product.get('brands', 'Не указано')}<br>"
        html += f"<b>Упаковка:</b> {product.get('quantity', 'Не указано')}<br>"
        html += f"<b>Порция:</b> {product.get('serving_size', 'Не указано')}</p>"
        html += "<hr>"

        if nutriments:
            html += """
            <table border="0" cellspacing="0" cellpadding="4">
            <tr>
                <th align="left">Показатель</th>
                <th align="right">На 100 г</th>
                <th align="right">На порцию</th>
            </tr>
            """
            def fmt_row(name, color, label=None):
                lbl = label or name.capitalize()
                val_100 = nutriments.get(f"{name}_100g", "-")
                val_serv = nutriments.get(f"{name}_serving", "-")
                return f"<tr><td>{lbl}</td><td align='right'><span style='color:{color}'>{val_100}</span></td><td align='right'><span style='color:{color}'>{val_serv}</span></td></tr>"

            html += fmt_row("kcal", "red", "Калории")
            html += fmt_row("protein", "green", "Белки")
            html += fmt_row("fat", "orange", "Жиры")
            html += fmt_row("carbs", "blue", "Углеводы")
            html += "</table>"
        else:
            html += "<p>Калории и БЖУ: <i>Не указано</i></p>"

        html += "<hr>"
        return html

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalorieFetcher()
    window.show()
    sys.exit(app.exec())
