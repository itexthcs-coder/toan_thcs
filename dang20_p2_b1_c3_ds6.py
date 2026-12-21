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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    sign = "-" if n < 0 else ""
    s = str(abs(n))
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return sign + '\\,'.join(reversed(res))

def bt_dang20_p2_b1_c3_ds6(self):
    b_start = -random.choice([1, 2, 3])
    t_mid = random.randint(4, 9)
    step_down = random.randint(t_mid + 1, t_mid + 3)
    t_end = t_mid - step_down
    while t_end < -3:
        step_down -= 1
        t_end = t_mid - step_down
    up_steps = t_mid - b_start
    total_floors = up_steps + step_down
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[->, line width=1pt] (0,-3.5)--(0,4.5);\n"
        "\\foreach \\y in {-3,-2,-1,0,1,2,3,4} {\\draw[line width=1pt] (-0.15,\\y)--(0.15,\\y);}\n"
        "\\fill (0,0) circle (1.8pt) node[right=5pt] {$0$ (Tầng trệt)};\n"
        "\\node[right=5pt] at (0,-1) {$-1$ (Hầm B1)};\n"
        "\\node[right=5pt] at (0,-2) {$-2$ (Hầm B2)};\n"
        "\\node[right=5pt] at (0,-3) {$-3$ (Hầm B3)};\n"
        "\\node[right=5pt] at (0,3) {$3$ (Tầng 3)};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    )
    noidungcauhoi = "Một tòa nhà đánh số tầng trệt là $0$, các tầng hầm phía dưới đánh số âm ($-1; -2; -3$) và các tầng phía trên đánh số dương ($1; 2; 3; \\dots$). Một thang máy xuất phát từ tầng $%s$, đi lên $%s$ tầng để tới tầng $%s$, sau đó đi xuống $%s$ tầng.\n" % (b_start, up_steps, t_mid, step_down) + tikz
    list_nb = [
        ("\\True Tầng hầm $B2$ nằm phía dưới tầng trệt $2$ tầng nên được ghi bởi số nguyên $-2$" % (),
         "Theo quy ước, tầng trệt là $0$, mỗi tầng phía dưới ứng với $-1$ đơn vị, nên $B2$ ứng với $-2$."),
        ("Tầng $%s$ nằm thấp hơn tầng $%s$ trên trục số thẳng đứng" % (t_mid, b_start),
         "Sai vì $%s > %s$ nên tầng $%s$ nằm cao hơn tầng $%s$." % (t_mid, b_start, t_mid, b_start))
    ]
    list_th = [
        ("\\True Để đi từ tầng $%s$ lên tầng $%s$, thang máy đã di chuyển qua $%s$ tầng" % (b_start, t_mid, up_steps),
         "Từ tầng $%s$ lên tầng trệt $0$ là $%s$ tầng, lên tiếp tầng $%s$ là $%s$ tầng, tổng cộng $%s$ tầng." % (b_start, -b_start, t_mid, t_mid, up_steps)),
        ("Tầng hầm $B3$ ($-3$) nằm gần tầng trệt ($0$) hơn tầng hầm $B1$ ($-1$)" % (),
         "Sai vì $B1$ cách tầng trệt $1$ tầng, còn $B3$ cách tầng trệt $3$ tầng.")
    ]
    list_vd = [
        ("\\True Sau khi đi xuống $%s$ tầng từ tầng $%s$, thang máy dừng lại ở tầng $%s$" % (step_down, t_mid, t_end),
         "Từ tầng $%s$ đi xuống $%s$ tầng sẽ qua tầng $0$ xuống tầng $%s$." % (t_mid, step_down, t_end)),
        ("Tổng số tầng thang máy đã di chuyển trong cả hai lượt là $%s$ tầng" % (abs(t_end - b_start)),
         "Sai vì lượt lên đi $%s$ tầng và lượt xuống đi $%s$ tầng, tổng cộng $%s + %s = %s$ tầng." % (up_steps, step_down, up_steps, step_down, total_floors))
    ]
    list_vdc = [
        ("\\True Ở vị trí dừng cuối cùng (tầng $%s$), thang máy nằm %s tầng trệt $%s$ tầng" % (t_end, "dưới" if t_end < 0 else ("ngang" if t_end == 0 else "trên"), abs(t_end)),
         "Số nguyên $%s$ biểu diễn tầng nằm %s tầng trệt $%s$ tầng." % (t_end, "dưới" if t_end < 0 else ("ngang" if t_end == 0 else "trên"), abs(t_end))),
        ("Nếu ở vị trí cuối cùng thang máy đi tiếp xuống $2$ tầng nữa thì lên đến tầng $%s$" % (t_end + 2),
         "Sai vì đi xuống là theo chiều âm nên phải giảm đi $2$, xuống tầng $%s$." % (t_end - 2))
    ]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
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
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
