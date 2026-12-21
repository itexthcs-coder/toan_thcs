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

def bt_dang20_p2_b5_c2_ds6(self):
    rong, dai = random.choice([(12, 18), (15, 20), (12, 20), (18, 24), (10, 15)])
    L = lcm2(rong, dai)
    nx, ny = L // dai, L // rong
    total_bricks = nx * ny
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) rectangle (3.6,3.6);\n"
        "\\draw[line width=1pt] (0,2.7) rectangle (1.2,3.6);\n"
        "\\draw[line width=1pt, dashed] (1.2,0)--(1.2,3.6) (2.4,0)--(2.4,3.6);\n"
        "\\draw[line width=1pt, dashed] (0,0.9)--(3.6,0.9) (0,1.8)--(3.6,1.8) (1.2,2.7)--(3.6,2.7);\n"
        "\\draw[<->, line width=1pt] (0,3.9)--(1.2,3.9) node[midway, above] {$%s\\text{ cm}$};\n"
        "\\draw[<->, line width=1pt] (-0.35,2.7)--(-0.35,3.6) node[midway, left] {$%s\\text{ cm}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (dai, rong)
    noidungcauhoi = "Một bạn học sinh dùng các tấm bìa hình chữ nhật giống hệt nhau có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$ để ghép khít (không chồng lên nhau, không cắt bìa) thành một hình vuông có cạnh nhỏ nhất.\n" % (dai, rong) + tikz
    list_nb = [
        ("\\True Độ dài cạnh hình vuông $x$ ($\\text{cm}$) phải thuộc tập hợp $\\text{BC}(%s, %s)$" % (dai, rong),
         "Vì ghép khít các hình chữ nhật dài $%s\\text{ cm}$, rộng $%s\\text{ cm}$ theo cùng một hướng để tạo cạnh $x$ nên $x \\vdots %s$ và $x \\vdots %s$." % (dai, rong, dai, rong)),
        ("Cạnh của hình vuông ghép được có thể bằng $\\text{ƯCLN}(%s, %s) = %s\\text{ cm}$" % (dai, rong, math.gcd(dai, rong)),
         "Sai vì cạnh hình vuông lớn hơn cả chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$, phải là bội chung chứ không phải ước chung." % (dai, rong))
    ]
    list_th = [
        ("\\True Cạnh hình vuông nhỏ nhất ghép được có độ dài bằng $%s\\text{ cm}$" % L,
         "Cạnh hình vuông nhỏ nhất là $\\text{BCNN}(%s, %s) = %s\\text{ cm}$." % (dai, rong, L)),
        ("Dọc theo một cạnh hình vuông nhỏ nhất, số tấm bìa theo chiều dài và chiều rộng đều là $%s$ tấm" % nx,
         "Sai vì dọc theo chiều dài xếp được $%s : %s = %s$ tấm, còn dọc theo chiều rộng xếp được $%s : %s = %s$ tấm." % (L, dai, nx, L, rong, ny))
    ]
    list_vd = [
        ("\\True Để ghép được hình vuông nhỏ nhất đó, cần dùng ít nhất $%s$ tấm bìa hình chữ nhật" % total_bricks,
         "Số tấm bìa cần dùng là $(%s : %s) \\cdot (%s : %s) = %s \\cdot %s = %s$ (tấm)." % (L, dai, L, rong, nx, ny, total_bricks)),
        ("Diện tích của hình vuông nhỏ nhất ghép được bằng $%s\\text{ cm}^2$" % (L * L + 20),
         "Sai vì diện tích hình vuông là $%s^2 = %s\\text{ cm}^2$." % (L, L * L))
    ]
    list_vdc = [
        ("\\True Chu vi của hình vuông nhỏ nhất ghép được bằng $%s\\text{ cm}$" % (4 * L),
         "Chu vi hình vuông cạnh $%s\\text{ cm}$ là $4 \\cdot %s = %s\\text{ cm}$." % (L, L, 4 * L)),
        ("Nếu ghép một hình vuông có cạnh gấp đôi cạnh nhỏ nhất thì chỉ cần dùng gấp đôi số tấm bìa ($%s$ tấm)" % (2 * total_bricks),
         "Sai vì cạnh gấp đôi thì diện tích gấp $4$ lần, nên cần $4 \\cdot %s = %s$ tấm bìa." % (total_bricks, 4 * total_bricks))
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
