import os
import eel

from engine.command import *
from engine.features import *




eel.init("GUI") 

    


os.system('start msedge.exe --app="http://localhost:8000/index.html"')

greet_me()
eel.start('index.html', mode=None, host='localhost', block=True)








