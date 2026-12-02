"""Per-pixel contrast and multiply blend, variant 5. Requires Pillow."""
from pathlib import Path
import argparse
from PIL import Image, ImageChops

def contrast_above_threshold(source, threshold=0.20):
    """Stretch V values among pixels with HSV brightness above threshold."""
    image = source.convert("HSV")
    hsv = image.load()
    selected = [hsv[x, y][2] for y in range(image.height) for x in range(image.width)
                if hsv[x, y][2] / 255 > threshold]
    if not selected:
        return source.convert("RGB")
    low, high = min(selected), max(selected)
    if low == high:
        return source.convert("RGB")
    for y in range(image.height):
        for x in range(image.width):
            h, s, v = hsv[x, y]
            if v / 255 > threshold:
                v = round((v-low) * 255 / (high-low))
                hsv[x, y] = (h, s, max(0, min(255, v)))
    return image.convert("RGB")

def multiply(base, layer):
    """Blend RGB images channel-by-channel: output = base * layer / 255."""
    layer = layer.convert("RGB").resize(base.size, Image.Resampling.LANCZOS)
    return ImageChops.multiply(base.convert("RGB"), layer)

def run(input_path, overlay_path, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    source = Image.open(input_path).convert("RGB")
    overlay = Image.open(overlay_path).convert("RGB")
    overlay = overlay.resize(source.size, Image.Resampling.LANCZOS)
    adjusted = contrast_above_threshold(source)
    result = multiply(adjusted, overlay)
    adjusted.save(output_dir / "contrast.png")
    result.save(output_dir / "result.png")
    return source, overlay, adjusted, result

def run_gui():
    import sys
    from PyQt5.QtCore import QTimer, Qt
    from PyQt5.QtGui import QPixmap
    from PyQt5.QtWidgets import (QApplication,QFileDialog,QHBoxLayout,QLabel,
        QLineEdit,QMainWindow,QMessageBox,QPushButton,QVBoxLayout,QWidget)
    app=QApplication(sys.argv)
    window=QMainWindow(); window.setWindowTitle("Лабораторная работа № 5 — вариант 5")
    window.resize(980,720); panel=QWidget(); layout=QVBoxLayout(panel)
    base=QLineEdit("assets/source.png"); layer=QLineEdit("assets/overlay.png")
    preview=QLabel("Предварительный просмотр результата")
    preview.setMinimumHeight(430); preview.setStyleSheet("background: white; border: 1px solid #bbb")
    preview.setScaledContents(False); layout.addWidget(preview,1)
    def file_row(title,edit):
        row=QHBoxLayout(); row.addWidget(QLabel(title)); row.addWidget(edit,1)
        button=QPushButton("Обзор…"); row.addWidget(button)
        def choose():
            path,_=QFileDialog.getOpenFileName(window,title,"","Изображения (*.png *.jpg *.jpeg *.bmp)")
            if path: edit.setText(path)
        button.clicked.connect(choose); layout.addLayout(row)
    file_row("Исходное изображение",base); file_row("Изображение слоя",layer)
    status=QLabel("Порог яркости: 20%     Наложение: Умножение")
    button=QPushButton("Обработать и сохранить"); layout.addWidget(button); layout.addWidget(status)
    def process():
        try:
            run(Path(base.text()),Path(layer.text()),Path("results"))
            pixmap=QPixmap("results/result.png").scaled(
                900,430,Qt.KeepAspectRatio,Qt.SmoothTransformation)
            preview.setPixmap(pixmap)
            status.setText("Готово: contrast.png и result.png сохранены в папке results")
        except Exception as error:
            QMessageBox.critical(window,"Ошибка обработки",str(error))
    button.clicked.connect(process); window.setCentralWidget(panel)
    if Path("results/result.png").exists():
        pixmap=QPixmap("results/result.png").scaled(
            900,430,Qt.KeepAspectRatio,Qt.SmoothTransformation)
        preview.setPixmap(pixmap)
    window.show()
    if "--capture" in sys.argv:
        def capture():
            window.grab().save("results/form.png")
            app.quit()
        QTimer.singleShot(1400,capture)
    app.exec_()

def main():
    p=argparse.ArgumentParser(description="ЛР5, вариант 5: контраст и умножение")
    p.add_argument("--gui",action="store_true",help="Открыть графическую форму")
    p.add_argument("--capture",action="store_true",help=argparse.SUPPRESS)
    p.add_argument("--input", type=Path, default=Path("assets/source.png"))
    p.add_argument("--overlay", type=Path, default=Path("assets/overlay.png"))
    p.add_argument("--output", type=Path, default=Path("results"))
    a=p.parse_args()
    if a.gui:
        run_gui(); return
    run(a.input,a.overlay,a.output)
    print(f"Изображения сохранены в {a.output.resolve()}")
if __name__ == "__main__": main()
