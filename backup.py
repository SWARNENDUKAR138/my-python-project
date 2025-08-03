import shutil
import datetime
import os


def backup_files(source,destination):
    today = datetime.date.today()
    backuup_file_name = os.path.join(destination, f"backup_{today}.tar.gz")
    
    shutil.make_archive(backuup_file_name.replace('.tar.gz',''),'gztar',source)

source = "/home/swarnendu-kar/Documents/swarnendu/Python-for-devops"
destination = "/home/swarnendu-kar/Documents/swarnendu/Python-for-devops/backups"

backup_files(source,destination)
