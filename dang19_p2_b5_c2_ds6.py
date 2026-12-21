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

def lcm2(a, b):
    return a * b // math.gcd(a, b)

def lcm3(a, b, c):
    return lcm2(lcm2(a, b), c)

def prime_factors_dict(n):
    d = {}
    p = 2
    temp = n
    while p * p <= temp:
        while temp % p == 0:
            d[p] = d.get(p, 0) + 1
            temp //= p
        p += 1
    if temp > 1:
        d[temp] = d.get(temp, 0) + 1
    return d

def fmt_pf(d):
    parts = []
    for p in sorted(d.keys()):
        e = d[p]
        if e == 1:
            parts.append(str(p))
        else:
            parts.append("%s^{%s}" % (p, e))
    return " \\cdot ".join(parts)

def bt_dang19_p2_b5_c2_ds6(self):
    t1, t2 = random.choice([(360, 420), (240, 360), (300, 420), (180, 240), (300, 360)])
    L = lcm2(t1, t2)
    mins = L // 60
    r1, r2 = L // t1, L // t2
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) rectangle (5.6,2.8);\n"
        "\\coordinate (S) at (2.8,0);\n"
        "\\fill (S) circle (1.5pt) node[below] {Vạch xuất phát};\n"
        "\\draw[->, line width=1pt] (2.9,0.2)--(4.1,0.2);\n"
        "\\draw[->, line width=1pt] (2.9,0.5)--(3.7,0.5);\n"
        "\\node[above] at (3.5,0.55) {VĐV 1, VĐV 2};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    )
    noidungcauhoi = "Hai vận động viên chạy xung quanh một sân vận động. Họ xuất phát tại cùng một thời điểm, cùng một vị trí và chạy cùng chiều với tốc độ không đổi. Vận động viên thứ nhất chạy một vòng sân hết $%s$ giây, vận động viên thứ hai chạy một vòng sân hết $%s$ giây.\n" % (t1, t2) + tikz
    list_nb = [
        ("\\True Thời gian (giây) từ lúc xuất phát đến lúc hai người gặp lại nhau tại vạch xuất phát là bội chung của $%s$ và $%s$" % (t1, t2),
         "Để gặp lại tại vạch xuất phát thì thời gian chạy phải vừa là bội của $%s$ giây vừa là bội của $%s$ giây." % (t1, t2)),
        ("Thời gian gặp lại nhau lần đầu tiên tại vạch xuất phát bằng $\\text{ƯCLN}(%s, %s)$" % (t1, t2),
         "Sai vì thời gian gặp lại nhau lần đầu phải là bội chung nhỏ nhất $\\text{BCNN}(%s, %s)$." % (t1, t2))
    ]
    list_th = [
        ("\\True Giá trị của $\\text{BCNN}(%s, %s)$ bằng $%s$ giây" % (t1, t2, L),
         "Phân tích ra thừa số nguyên tố tìm được $\\text{BCNN}(%s, %s) = %s$." % (t1, t2, L)),
        ("Sau đúng $%s$ giây thì hai vận động viên mới gặp nhau lần đầu ở vạch xuất phát" % (t1 + t2),
         "Sai vì $%s$ giây không chia hết cho $%s$ giây và $%s$ giây." % (t1 + t2, t1, t2))
    ]
    list_vd = [
        ("\\True Hai vận động viên gặp nhau lần đầu tại vạch xuất phát sau $%s$ phút" % mins,
         "Đổi đơn vị: $%s$ giây $= %s : 60 = %s$ phút." % (L, L, mins)),
        ("Khi gặp nhau lần đầu tại vạch xuất phát, cả hai vận động viên chạy được số vòng bằng nhau" % (),
         "Sai vì người thứ nhất chạy nhanh hơn nên chạy được $%s$ vòng, còn người thứ hai chạy được $%s$ vòng." % (r1, r2))
    ]
    list_vdc = [
        ("\\True Lúc gặp lại nhau lần đầu, tổng số vòng sân cả hai người đã chạy là $%s$ vòng" % (r1 + r2),
         "Người thứ nhất chạy $%s : %s = %s$ vòng, người thứ hai chạy $%s : %s = %s$ vòng. Tổng số vòng là $%s + %s = %s$ vòng." % (L, t1, r1, L, t2, r2, r1, r2, r1 + r2)),
        ("Sau $%s$ phút kể từ lúc xuất phát, hai người vẫn chưa từng gặp nhau lần nào tại vạch xuất phát" % (mins + 1),
         "Sai vì ở mốc $%s$ phút ($< %s$ phút), họ đã gặp nhau tại vạch xuất phát lần đầu tiên." % (mins, mins + 1))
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
