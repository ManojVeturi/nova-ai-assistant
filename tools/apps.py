import subprocess

def open_firefox():
    subprocess.Popen(["firefox"])

def open_terminal():
    subprocess.Popen(["gnome-terminal"])

def open_files():
    subprocess.Popen(["nautilus"])
