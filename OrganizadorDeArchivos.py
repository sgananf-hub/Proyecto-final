import os
import shutil

class FolderManager:
    
    def __init__(self, base_path):
        self.base_path = base_path
        # Verifica si la carpeta base ya existe.
        if not os.path.exists(base_path):
            # Si no existe, la crea
            os.makedirs(base_path)
            print(f"Created base folder: {base_path}")
        else:
            print(f"Base folder already exists: {base_path}")

    def create_folder(self, folder_name):
        # Une la ruta base con el nombre de la carpeta para obtener la ruta completa.
        path = os.path.join(self.base_path, folder_name)
        # Comprueba si la carpeta ya existe.
        if not os.path.exists(path):
            # Si no existe, la crea.
            os.makedirs(path)
            print(f"Folder created: {path}")
        else:
            print(f"Folder already exists: {path}")

    def list_folders(self):
        # Obtiene todos los elementos (archivos y carpetas) dentro de la ruta base.
        items = os.listdir(self.base_path)
        # Filtra la lista para incluir solo las carpetas.
        folders = [f for f in items if os.path.isdir(os.path.join(self.base_path, f))]
        print(f"Folders inside {self.base_path}: {folders}")
        return folders

    def delete_folder_empty(self, folder_name):
        # Construye la ruta completa a la carpeta.
        path = os.path.join(self.base_path, folder_name)
        # Verifica si la ruta existe y es una carpeta.
        if os.path.exists(path) and os.path.isdir(path):
            try:
                # Intenta eliminar la carpeta. Solo funciona si está vacía.
                os.rmdir(path)  
                print(f"Empty folder deleted: {path}")
            except OSError as e:
                # Captura el error si la carpeta no está vacía.
                print(f"Error deleting empty folder {path}: {e} (Is it empty?)")
        else:
            print(f"Folder not found or is not a directory: {path}")
    
    def delete_folder(self, folder_name):
        # Construye la ruta completa a la carpeta.
        path = os.path.join(self.base_path, folder_name)
        try:
            # Verifica si la ruta existe y es una carpeta.
            if os.path.exists(path) and os.path.isdir(path):
                # Elimina la carpeta y todo su contenido de forma recursiva.
                shutil.rmtree(path)
                print(f"Folder and its contents deleted: {path}")
            else:
                print(f"Folder not found or is not a directory: {path}")
        except PermissionError:
            # Maneja el error si no se tienen permisos para eliminar.
            print(f"Permission denied: cannot delete {path}")
        except Exception as e:
            # Captura cualquier otra excepción inesperada.
            print(f"Error deleting folder {path}: {e}")

    def organize_file(self, file_path):
        # Este método está pensado para ser sobrescrito por las clases hijas.
        # En la clase base, solo imprime un mensaje genérico.
        print(f"Organizing generic file: {file_path}")

class ExcelOrganizer(FolderManager):
    
    def __init__(self, base_path):
        # Llama al constructor de la clase base (FolderManager) para inicializar self.base_path
        super().__init__(base_path)
        self.excel_folder_name = "ExcelFiles"
        # Crea la carpeta específica para archivos de Excel dentro de la ruta base.
        self.create_folder(self.excel_folder_name)
        print(f"ExcelOrganizer initialized at {base_path} with target folder '{self.excel_folder_name}'")

    def organize_file(self, file_path):
        # Obtiene el nombre del archivo de la ruta completa.
        file_name = os.path.basename(file_path)
        # Construye la ruta de destino para el archivo.
        destination_path = os.path.join(self.base_path, self.excel_folder_name, file_name)
        
        # Verifica si el archivo es realmente un archivo .xlsx.
        if file_name.lower().endswith((".xlsx", ".xls")):
            try:
                # Mueve el archivo a la carpeta de destino.
                shutil.move(file_path, destination_path)
                print(f"Organized Excel file: '{file_name}' to '{self.excel_folder_name}'")
            except FileNotFoundError:
                print(f"Error: Excel file '{file_name}' not found at '{file_path}'")
            except Exception as e:
                print(f"Error organizing Excel file '{file_name}': {e}")
        else:
            print(f"Skipping non-Excel file: {file_name}")

class PdfOrganizer(FolderManager):
    
    def __init__(self, base_path):
        # Llama al constructor de la clase base.
        super().__init__(base_path)
        self.pdf_folder_name = "PdfFiles"
        # Crea la carpeta específica para archivos PDF.
        self.create_folder(self.pdf_folder_name)
        print(f"PdfOrganizer initialized at {base_path} with target folder '{self.pdf_folder_name}'")

    def organize_file(self, file_path):
        # Obtiene el nombre del archivo.
        file_name = os.path.basename(file_path)
        # Construye la ruta de destino.
        destination_path = os.path.join(self.base_path, self.pdf_folder_name, file_name)
        
        # Verifica si el archivo es un .pdf.
        if file_name.lower().endswith(".pdf"):
            try:
                # Mueve el archivo.
                shutil.move(file_path, destination_path)
                print(f"Organized PDF file: '{file_name}' to '{self.pdf_folder_name}'")
            except FileNotFoundError:
                print(f"Error: PDF file '{file_name}' not found at '{file_path}'")
            except Exception as e:
                print(f"Error organizing PDF file '{file_name}': {e}")
        else:
            print(f"Skipping non-PDF file: {file_name}")

class WordOrganizer(FolderManager):
    
    def __init__(self, base_path):
        # Llama al constructor de la clase base.
        super().__init__(base_path)
        self.word_folder_name = "WordFiles"
        # Crea la carpeta específica para archivos de Word.
        self.create_folder(self.word_folder_name)
        print(f"WordOrganizer initialized at {base_path} with target folder '{self.word_folder_name}'")

    def organize_file(self, file_path):
        # Obtiene el nombre del archivo.
        file_name = os.path.basename(file_path)
        # Construye la ruta de destino.
        destination_path = os.path.join(self.base_path, self.word_folder_name, file_name)
        
        # Verifica si el archivo es un .docx o .doc.
        if file_name.lower().endswith((".docx", ".doc")):
            try:
                # Mueve el archivo.
                shutil.move(file_path, destination_path)
                print(f"Organized Word file: '{file_name}' to '{self.word_folder_name}'")
            except FileNotFoundError:
                print(f"Error: Word file '{file_name}' not found at '{file_path}'")
            except Exception as e:
                print(f"Error organizing Word file '{file_name}': {e}")
        else:
            print(f"Skipping non-Word file: {file_name}")

# Función para organizar todos los archivos de una carpeta base
def organize_all_files(base_path):
    excel_org = ExcelOrganizer(base_path)
    pdf_org = PdfOrganizer(base_path)
    word_org = WordOrganizer(base_path)
    for file in os.listdir(base_path):
        file_path = os.path.join(base_path, file)
        if os.path.isfile(file_path):
            if file.lower().endswith((".xlsx", ".xls")):
                excel_org.organize_file(file_path)
            elif file.lower().endswith(".pdf"):
                pdf_org.organize_file(file_path)
            elif file.lower().endswith((".docx", ".doc")):
                word_org.organize_file(file_path)
            else:
                print(f"Tipo de archivo no soportado: {file}")

# Bloque de prueba para crear archivos de ejemplo y probar los organizadores
if __name__ == "__main__":
    base = r"C:\Users\ganan\OneDrive\Documentos\UC\OOP"
    test_files = [
        "Excel.xlsx",
        "Piloto.pdf",
        "Notas.docx"
    ]

    print("Verificando archivos de prueba...")
    for file in test_files:
        path = os.path.join(base, file)
        if not os.path.exists(path):
            with open(path, "w") as f:
                f.write(f"Esto es una prueba {file}")
            print(f"Archivo creado: {file}")

    # Organizar todos los archivos automáticamente
    organize_all_files(base)
