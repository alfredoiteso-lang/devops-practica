import shutil
import datetime
import os

# Carpeta a respaldar
SOURCE = "scripts"      # Puedes cambiar esta ruta si quieres respaldar otra carpeta

# Carpeta donde se guardarán los backups y logs
BACKUP_DIR = "backups"
LOG_DIR = "logs"

# Crear carpetas si no existen
os.makedirs(BACKUP_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# Crear nombre de backup con fecha y hora
date = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
backup_name = f"backup_{date}"

# Crear archivo ZIP del backup
shutil.make_archive(f"{BACKUP_DIR}\\{backup_name}", 'zip', SOURCE)

# Registrar el backup en un log
with open(f"{LOG_DIR}\\backup.log", "a") as log_file:
    log_file.write(f"{date} - Backup creado: {backup_name}.zip\n")

print("Backup completado correctamente")
