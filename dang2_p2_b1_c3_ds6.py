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

def bt_dang2_p2_b1_c3_ds6(self):
    valid_pts = []
    for b in [-5, -4]:
        for e in [-2, -1]:
            if e - b < 2:
                continue
            for c in [1, 2, 3]:
                for a in [4, 5, 6]:
                    if a - c >= 2 and abs(b) != abs(a):
                        valid_pts.append((b, e, c, a))
    b, e, c, a = random.choice(valid_pts)
    abs_b = abs(b)
    abs_e = abs(e)
    dist_ec = c - e
    wrong_dist_ec = abs(c - abs_e) if abs(c - abs_e) != dist_ec else 1

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[->, line width=1pt] (-6,0)--(6.5,0);\n"
        "\\foreach \\x in {-5,-4,-3,-2,-1,0,1,2,3,4,5,6} {\\draw[line width=1pt] (\\x,0.12)--(\\x,-0.12);}\n"
        "\\fill (0,0) circle (1.8pt) node[below=4pt] {$0$} node[above=4pt] {$O$};\n"
        "\\fill (1,0) circle (1.5pt) node[below=4pt] {$1$};\n"
        "\\fill (-1,0) circle (1.5pt) node[below=4pt] {$-1$};\n"
        "\\fill (%s,0) circle (2pt) node[above=4pt] {$B$};\n"
        "\\fill (%s,0) circle (2pt) node[above=4pt] {$E$};\n"
        "\\fill (%s,0) circle (2pt) node[above=4pt] {$C$};\n"
        "\\fill (%s,0) circle (2pt) node[above=4pt] {$A$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
        % (b, e, c, a)
    )
    noidungcauhoi = "Quan sát trục số nằm ngang với các điểm $A, B, C, E$ như hình vẽ dưới đây.\n" + tikz
    list_nb = [
        ("\\True Điểm $B$ biểu diễn số $%s$ và điểm $E$ biểu diễn số $%s$" % (b, e),
         "Từ gốc $O$ đi sang trái $%s$ đơn vị là điểm $E$ ($%s$), đi sang trái $%s$ đơn vị là điểm $B$ ($%s$)." % (abs_e, e, abs_b, b)),
        ("Điểm $C$ biểu diễn số $%s$ và điểm $A$ biểu diễn số $%s$" % (c - 1, a - 1),
         "Sai vì đếm từ gốc $O$ sang phải: điểm $C$ biểu diễn số $%s$ và điểm $A$ biểu diễn số $%s$." % (c, a))
    ]
    list_th = [
        ("\\True Điểm $E$ nằm cách gốc $O$ một khoảng bằng $%s$ đơn vị về phía bên trái" % abs_e,
         "Điểm $E$ ứng với $%s$ nên nằm bên trái gốc $O$ và cách gốc $O$ đúng $%s$ đơn vị." % (e, abs_e)),
        ("Khoảng cách từ điểm $B$ đến gốc $O$ nhỏ hơn khoảng cách từ điểm $C$ đến gốc $O$",
         "Sai vì $B$ cách $O$ là $%s$ đơn vị, còn $C$ cách $O$ là $%s$ đơn vị ($%s > %s$)." % (abs_b, c, abs_b, c))
    ]
    list_vd = [
        ("\\True Trên trục số, điểm $B$ nằm trước điểm $E$ nên $%s < %s$" % (b, e),
         "Theo chiều dương từ trái sang phải, điểm $B$ ($%s$) nằm bên trái điểm $E$ ($%s$) nên $%s < %s$." % (b, e, b, e)),
        ("Khoảng cách giữa hai điểm $E$ và $C$ trên trục số là $%s$ đơn vị" % wrong_dist_ec,
         "Sai vì $E$ ở vị trí $%s$ và $C$ ở vị trí $%s$, cách nhau $%s + %s = %s$ đơn vị." % (e, c, abs_e, c, dist_ec))
    ]
    list_vdc = [
        ("\\True Từ điểm $E$ ($%s$) di chuyển $%s$ đơn vị theo chiều dương thì đi đến đúng điểm $C$ ($%s$)" % (e, dist_ec, c),
         "Từ $%s$ sang phải $%s$ đơn vị đến $O$ ($0$), đi tiếp $%s$ đơn vị nữa đến $C$ ($%s$), tổng cộng đi $%s$ đơn vị." % (e, abs_e, c, c, dist_ec)),
        ("Hai điểm $B$ và $A$ nằm đối xứng với nhau qua gốc $O$",
         "Sai vì $B$ cách $O$ $%s$ đơn vị, còn $A$ cách $O$ $%s$ đơn vị ($%s \\neq %s$)." % (abs_b, a, abs_b, a))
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
