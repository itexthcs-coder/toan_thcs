import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang8_p2_b5_c9_hh7(self):
    a = random.randint(8, 20)
    b = random.randint(3, min(7, a - 2))
    noidungcauhoi = ('Cho $\\Delta ABC$ có $\\widehat{BAC} = 135^\\circ$, ba đường cao $AI, BJ, CK$ cắt nhau tại trực tâm $H$ ($I \\in BC$; $J, K$ nằm trên đường thẳng chứa $AC, AB$). Biết $BC = %s\\text{ cm}$ và $CK = %s\\text{ cm}$.' % (str(a), str(b)))
    list_1 = ['\\True Trực tâm $H$ nằm bên ngoài $\\Delta ABC$', 'Trực tâm $H$ nằm bên trong $\\Delta ABC$']
    lg_1 = 'Vì $\\widehat{BAC} = 135^\\circ > 90^\\circ$ nên $\\Delta ABC$ là tam giác tù, do đó trực tâm $H$ nằm bên ngoài tam giác.'

    list_2 = ['\\True $\\Delta AKC$ là tam giác vuông cân tại $K$ nên $AK = %s\\text{ cm}$' % str(b), '$\\Delta AKC$ vuông tại $K$ có $\\widehat{KAC} = 35^\\circ$']
    lg_2 = 'Vì $\\widehat{KAC}$ kề bù với $\\widehat{BAC} = 135^\\circ$ nên $\\widehat{KAC} = 45^\\circ$. Trong $\\Delta AKC$ vuông tại $K$ có $\\widehat{KAC} = 45^\\circ$ nên $\\widehat{KCA} = 45^\\circ$, suy ra $\\Delta AKC$ vuông cân tại $K$, do đó $AK = CK = %s\\text{ cm}$.' % str(b)

    list_3 = ['\\True $\\Delta HAK = \\Delta BCK$ (g.c.g) nên $AH = %s\\text{ cm}$' % str(a), 'Độ dài đoạn thẳng $AH = %s\\text{ cm}$' % str(2 * b)]
    lg_3 = 'Ta có $\\widehat{HAK} = \\widehat{BCK}$ (cùng phụ với $\\widehat{H}$ trong hai tam giác vuông $AHK$ và $HIC$), $AK = CK$, $\\widehat{AKH} = \\widehat{CKB} = 90^\\circ$ nên $\\Delta HAK = \\Delta BCK$ (g.c.g), suy ra $AH = BC = %s\\text{ cm}$.' % str(a)

    list_4 = ['\\True Số đo góc $\\widehat{BHC} = 45^\\circ$', 'Số đo góc $\\widehat{BHC} = 135^\\circ$']
    lg_4 = 'Xét $\\Delta HJC$ vuông tại $J$ có $\\widehat{HCJ} = \\widehat{KCA} = 45^\\circ$ nên $\\widehat{JHC} = 45^\\circ$, tức là $\\widehat{BHC} = 45^\\circ$.' 
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        a1 = random.choice(list_1)
        a2 = random.choice(list_2)
        a3 = random.choice(list_3)
        a4 = random.choice(list_4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg_1, lg_2, lg_3, lg_4]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
