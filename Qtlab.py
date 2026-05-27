import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QTextEdit, 
                             QFileDialog, QMessageBox)
from PyQt6.QtGui import QAction

class TextEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_file = None  # Змінна для відстеження відкритого файлу
        self.initUI()

    def initUI(self):
        # 1. Налаштування головного вікна та центрального віджета
        self.text_edit = QTextEdit()
        self.setCentralWidget(self.text_edit)
        self.setWindowTitle('Текстовий редактор')
        self.setGeometry(300, 300, 800, 600)

        # 2. Створення панелі меню
        menubar = self.menuBar()
        menubar.setNativeMenuBar(False)
        file_menu = menubar.addMenu('Файл')

        # 3. Створення дій (Actions) для меню
        
        # Дія: Новий файл
        new_action = QAction('Новий', self)
        new_action.setShortcut('Ctrl+N')
        new_action.triggered.connect(self.new_file)
        file_menu.addAction(new_action)

        # Дія: Відкрити файл
        open_action = QAction('Відкрити...', self)
        open_action.setShortcut('Ctrl+O')
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        # Дія: Зберегти файл
        save_action = QAction('Зберегти', self)
        save_action.setShortcut('Ctrl+S')
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)

        # Дія: Зберегти файл як
        save_as_action = QAction('Зберегти як', self)
        save_as_action.setShortcut('Ctrl+Shift+S') # Стандартная комбинация для Save As
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)
        
        file_menu.addSeparator() # Розділювач лінією

        # Дія: Вихід
        exit_action = QAction('Вихід', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

    # --- Функції обробки подій ---

    def new_file(self):
        self.text_edit.clear()
        self.current_file = None
        self.setWindowTitle('Текстовий редактор - Новий файл')

    def open_file(self):
        # Виклик стандартного діалогового вікна Qt для вибору файлу
        file_name, _ = QFileDialog.getOpenFileName(
            self, 'Відкрити файл', '', 'Текстові файли (*.txt);;Всі файли (*)'
        )
        if file_name:
            try:
                with open(file_name, 'r', encoding='utf-8') as file:
                    self.text_edit.setText(file.read())
                self.current_file = file_name
                self.setWindowTitle(f'Текстовий редактор - {self.current_file}')
            except Exception as e:
                QMessageBox.warning(self, 'Помилка', f'Не вдалося прочитати файл:\n{str(e)}')

    def save_file(self):
        # Якщо файл вже було відкрито або збережено раніше — перезаписуємо його
        if self.current_file:
            try:
                with open(self.current_file, 'w', encoding='utf-8') as file:
                    file.write(self.text_edit.toPlainText())
            except Exception as e:
                QMessageBox.warning(self, 'Помилка', f'Не вдалося зберегти файл:\n{str(e)}')
        # Якщо це новий файл — викликаємо діалог збереження
        else:
            file_name, _ = QFileDialog.getSaveFileName(
                self, 'Зберегти файл як', '', 'Текстові файли (*.txt);;Всі файли (*)'
            )
            if file_name:
                try:
                    with open(file_name, 'w', encoding='utf-8') as file:
                        file.write(self.text_edit.toPlainText())
                    self.current_file = file_name
                    self.setWindowTitle(f'Текстовий редактор - {self.current_file}')
                except Exception as e:
                    QMessageBox.warning(self, 'Помилка', f'Не вдалося зберегти файл:\n{str(e)}')

    def save_file_as(self):
        # Завжди викликаємо діалогове вікно для вибору місця та імені файлу
        file_name, _ = QFileDialog.getSaveFileName(
            self, 'Зберегти файл як', '', 'Текстові файли (*.txt);;Всі файли (*)'
        )
        if file_name:
            try:
                with open(file_name, 'w', encoding='utf-8') as file:
                    file.write(self.text_edit.toPlainText())
                self.current_file = file_name
                self.setWindowTitle(f'Текстовий редактор - {self.current_file}')
            except Exception as e:
                QMessageBox.warning(self, 'Помилка', f'Не вдалося зберегти файл:\n{str(e)}')

if __name__ == '__main__':
    # Створення об'єкта програми Qt та запуск циклу подій
    app = QApplication(sys.argv)
    editor = TextEditor()
    editor.show()
    sys.exit(app.exec())