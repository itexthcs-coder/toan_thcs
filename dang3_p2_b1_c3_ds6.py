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

def bt_dang3_p2_b1_c3_ds6(self):
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.75, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[->, line width=1pt] (0,-4.5)--(0,4.5);\n"
        "\\foreach \\y in {-4,-3,-2,-1,0,1,2,3,4} {\\draw[line width=1pt] (-0.12,\\y)--(0.12,\\y);}\n"
        "\\fill (0,0) circle (1.8pt) node[left=4pt] {$O$} node[right=4pt] {$0$};\n"
        "\\node[right=4pt] at (0,1) {$1$};\n"
        "\\node[right=4pt] at (0,-1) {$-1$};\n"
        "\\fill (0,3) circle (2pt) node[left=4pt] {$M$};\n"
        "\\fill (0,-2) circle (2pt) node[left=4pt] {$N$};\n"
        "\\fill (0,-4) circle (2pt) node[left=4pt] {$P$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    )
    noidungcauhoi = "Xét trục số thẳng đứng (chiều dương hướng từ dưới lên trên) với các điểm $M, N, P$ như hình vẽ.\n" + tikz
    list_nb = [
        ("\\True Điểm $M$ biểu diễn số $3$, điểm $N$ biểu diễn số $-2$ và điểm $P$ biểu diễn số $-4$",
         "Từ gốc $O$ đi lên $3$ đơn vị là $M$ ($3$); đi xuống $2$ đơn vị là $N$ ($-2$); đi xuống $4$ đơn vị là $P$ ($-4$)."),
        ("Các số nguyên âm $N, P$ nằm ở phía trên gốc $O$",
         "Sai vì chiều dương hướng lên trên nên các số nguyên âm nằm phía dưới gốc $O$.")
    ]
    list_th = [
        ("\\True Điểm $P$ nằm phía dưới điểm $N$ nên số biểu diễn của $P$ nhỏ hơn của $N$",
         "Ta có $P$ ứng với $-4$ và $N$ ứng với $-2$, mà $-4 < -2$."),
        ("Khoảng cách từ điểm $M$ đến gốc $O$ lớn hơn khoảng cách từ điểm $P$ đến gốc $O$",
         "Sai vì $M$ cách $O$ là $3$ đơn vị, còn $P$ cách $O$ là $4$ đơn vị ($3 < 4$).")
    ]
    list_vd = [
        ("\\True Hai điểm $M$ và $N$ nằm cách nhau $5$ đơn vị trên trục số",
         "$M$ ở phía trên $O$ $3$ đơn vị, $N$ ở phía dưới $O$ $2$ đơn vị, nên khoảng cách giữa $M$ và $N$ là $3 + 2 = 5$ đơn vị."),
        ("Nếu từ điểm $P$ di chuyển lên trên $3$ đơn vị thì ta đi đến điểm $0$",
         "Sai vì $P$ cách $O$ là $4$ đơn vị nên đi lên $3$ đơn vị chỉ đến điểm $-1$.")
    ]
    list_vdc = [
        ("\\True Từ điểm $N$ ($-2$) di chuyển lên trên $5$ đơn vị theo chiều dương ta đến đúng điểm $M$ ($3$)",
         "Từ $-2$ lên $O$ hết $2$ đơn vị, lên tiếp $3$ đơn vị đến $M$ ($3$), tổng cộng $5$ đơn vị."),
        ("Không có điểm nào trên trục số cách đều hai điểm $P$ ($-4$) và $N$ ($-2$)",
         "Sai vì điểm $-3$ nằm chính giữa $P$ và $N$ (cùng cách $P$ và $N$ $1$ đơn vị).")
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
