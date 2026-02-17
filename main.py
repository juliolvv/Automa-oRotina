import keyboard
import os
import time 
import pyautogui

def rotina():
    time.sleep(1)
    pyautogui.press('win')
    time.sleep(0.5)
    pyautogui.write('Opera')
    pyautogui.press('enter')
    time.sleep(1)
    pyautogui.write('https://www.youtube.com')
    pyautogui.press('enter')
    time.sleep(4)
    pyautogui.press('win')
    time.sleep(0.5)
    pyautogui.write('Discord')
    pyautogui.press('enter')
    time.sleep(1)
    pyautogui.press('win')
    time.sleep(0.5)
    pyautogui.write('Whatsapp')
    pyautogui.press('enter')
    time.sleep(1)

keyboard.add_hotkey('ctrl+alt+v', rotina)

print("Pressione Ctrl + Alt + V para executar a rotina.")
keyboard.wait('esc')  # Pressione Esc para sair do programa