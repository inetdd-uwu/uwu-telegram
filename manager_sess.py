import os



def new_sess():
    dirsess = "session/"
    sess = input("session >>> # ").strip().lower()
    if (sess == ""):
        sess = "default"

    return dirsess + sess

def info_sess():
    dirsession = "session"
    for dir in os.listdir(dirsession):
        fdir = os.path.join(dirsession, dir)
        if(os.path.isdir(fdir)):
            return dir


def delete_sess(dir = "default"):
    if(os.path.exists("session/" + dir)):
        shutil.rmtree("session/" + dir)
        print(f"session delete >>> {dir}\n")
    else: print("not found session >>> !")
