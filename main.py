import mss.tools
from PIL import Image
import pyautogui
import time
import numpy as np
import threading
import mss
from pynput import keyboard
from pynput.keyboard import Controller

stroke = Controller()

# 100 keyboard keystrokes per second
pyautogui.PAUSE = 0.01


class CloneHero:
    def __init__(self):
        self.stop_game = False
        self.stop_h = False

        # vars for if key is currently held down
        self.A = False
        self.S = False
        self.J = False
        self.K = False
        self.L = False

        self.screenshot = None

        # vertical line pixel within the screenshot for each key
        self.green = 70
        self.red = 198
        self.yellow = 332
        self.blue = 461
        self.orange = 597

    def startGame(self):
        # start pressing h every 25 seconds to unlock star bonus in game
        h = threading.Thread(target=self.runStarBonus, daemon=True, args=())

        # make sure "h" thread is finished/joined before it starts again
        if h.is_alive():
            h.join()
        self.prompt_for_players()
        self.stop_h = False
        h.start()

        listener = keyboard.Listener(on_press=self.on_press)
        listener.start()
        with mss.mss() as sct:
            while True:
                # screenshot
                sct_img = sct.grab(self.monitor)
                img = Image.new("RGB", sct_img.size)
                pixels = zip(sct_img.raw[2::4], sct_img.raw[1::4], sct_img.raw[0::4])
                img.putdata(list(pixels))
                self.screenshot = np.array(img)

                # each thread will check for each color gem
                g = threading.Thread(target=self.keyAnalyzer, daemon=True, args=(self.green, 'a', self.A))
                r = threading.Thread(target=self.keyAnalyzer, daemon=True, args=(self.red, 's', self.S))
                y = threading.Thread(target=self.keyAnalyzer, daemon=True, args=(self.yellow, 'j', self.J))
                b = threading.Thread(target=self.keyAnalyzer, daemon=True, args=(self.blue, 'k', self.K))
                o = threading.Thread(target=self.keyAnalyzer, daemon=True, args=(self.orange, 'l', self.L))

                # start each thread
                g.start()
                r.start()
                y.start()
                b.start()
                o.start()

                # wait for all threads so we can start next screenshot cycle
                g.join()
                r.join()
                y.join()
                b.join()
                o.join()

                # When Interupt key "b" is pressed,Stop while loop and ask for gametype
                if self.stop_game == True:
                    self.stop_game = False
                    self.stop_h = True
                    # reruns start game for new player count or to break while loop
                    self.startGame()

    # Ask for number of players in session
    def prompt_for_players(self):
        while True:
            try:
                gametype = int(input("Enter Number of Players (1 or 2): "))
                if gametype == 1:
                    self.monitor = {"left": 950, "top": 1090, "width": 700, "height": 15}
                    print("Single Player Selected")
                    print('Press "b" Key to Change Selection')
                    break
                if gametype == 2:
                    self.monitor = {"left": 468, "top": 1090, "width": 700, "height": 15}
                    print("2 Players Selected")
                    print('Press "b" Key to Change Selection')
                    break
                else:
                    print("Enter 1 or 2 for Number of Players")
            except ValueError:
                print("Invalid input. Please enter a numeric value (1 or 2).")

    # Ends loop in start game
    def on_press(self, key):
        try:
            if key.char == 'b':  # Choose 'b' as the key to stop the while loop
                self.stop_game = True
                return False  # Stop listener
        except AttributeError:
            pass

    def runStarBonus(self):
        while True:
            time.sleep(25)
            pyautogui.press('h')
            if self.stop_h == True:
                break

    def keyAnalyzer(self, x, keypress, keydown):
        for j in range(len(self.screenshot)):
            curPixel = self.screenshot[j][x]
            if keydown:
                if keypress == 'a' and (Color.isGreen(curPixel) or Color.isTeal(curPixel)):
                    return
                if keypress == 's' and (Color.isRed(curPixel) or Color.isTeal(curPixel)):
                    return
                if keypress == 'j' and (Color.isYellow(curPixel) or Color.isTeal(curPixel)):
                    return
                if keypress == 'k' and (Color.isBlue(curPixel) or Color.isTeal(curPixel)):
                    return
                if keypress == 'l' and (Color.isYellow(curPixel) or Color.isTeal(curPixel)):
                    return
            else:
                if Color.isWhite(curPixel) or Color.isTeal(curPixel):
                    pyautogui.keyDown(keypress)
                    if (keypress == 'a'):
                        self.A = True
                        stroke.press('q')
                        stroke.release("q")

                    elif (keypress == 's'):
                        self.S = True
                        stroke.press('q')
                        stroke.release("q")

                    elif (keypress == 'j'):
                        self.J = True
                        stroke.press('q')
                        stroke.release("q")

                    elif (keypress == 'k'):
                        self.K = True
                        stroke.press('q')
                        stroke.release("q")

                    elif (keypress == 'l'):
                        self.L = True
                        stroke.press('q')
                        stroke.release("q")
                    return
        if (keydown):
            pyautogui.keyUp(keypress)
            if (keypress == 'a'):
                self.A = False
            elif (keypress == 's'):
                self.S = False
            elif (keypress == 'j'):
                self.J = False
            elif (keypress == 'k'):
                self.K = False
            elif (keypress == 'l'):
                self.L = False


class Color:
    @staticmethod
    def isWhite(color):
        r, g, b = color
        L = 0.299 * r + 0.587 * g + 0.114 * b
        return L > 220

    @staticmethod
    def isRed(color):
        r, g, b = color
        threshold = max(r, g, b)
        return (
                threshold > 8
                and r == threshold
                and g < threshold * 0.5
                and b < threshold * 0.5
        )

    @staticmethod
    def isGreen(color):
        r, g, b = color
        threshold = max(r, g, b)
        return (
                threshold > 8
                and g == threshold
                and r < threshold * 0.5
                and b < threshold * 0.5
        )

    @staticmethod
    def isBlue(color):
        r, g, b = color
        threshold = max(r, g, b)
        return (
                threshold > 8
                and r < 150
                and b > 150
        )

    @staticmethod
    def isYellow(color):
        r, g, b = color
        threshold = max(r, g, b)
        return (
                threshold > 8
                and r >= 130
                and g >= 130
                and b <= 100
        )

    @staticmethod
    def isTeal(color):
        r, g, b = color
        return (
                b > 120 and g > 120 and ((g >= b and b >= r) or (b >= g and g >= r)) and r < 100
        )


if __name__ == '__main__':
    try:
        clonehero = CloneHero()
        clonehero.startGame()
    except KeyboardInterrupt:
        print("Gracefully Shutting Down...")


