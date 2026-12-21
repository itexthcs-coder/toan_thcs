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

def bt_dang20_p2_b2_c3_ds6(self):
    v1 = random.choice([11, 13, 15])
    v2 = random.choice([6, 8, 9])
    v3 = -random.choice([6, 7, 9])
    t = random.choice([1, 2])
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (-3,0)--(3.5,0);\n"
        "\\draw[line width=1pt] (-2.2,0.12)--(-2.2,-0.12);\n"
        "\\draw[line width=1pt] (0,0.12)--(0,-0.12);\n"
        "\\draw[line width=1pt] (2.6,0.12)--(2.6,-0.12);\n"
        "\\node[above=3pt] at (-2.2,0) {$A$};\n"
        "\\node[above=3pt] at (0,0) {$C$};\n"
        "\\node[above=3pt] at (2.6,0) {$B$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    )
    noidungcauhoi = "Hai ca nô cùng xuất phát từ bến $C$ trên một đoạn sông thẳng (hình vẽ). Quy ước chiều từ $C$ đến $B$ là chiều dương (vận tốc và quãng đường về phía $B$ là số dương, về phía $A$ là số âm).\n" + tikz + "Xét trường hợp sau $%s$ giờ chạy với vận tốc không đổi." % t
    list_nb = [
        ("\\True Nếu ca nô I chạy với vận tốc $%s\\text{ km/h}$ và ca nô II chạy với vận tốc $%s\\text{ km/h}$ thì cả hai ca nô cùng đi về phía $B$" % (v1, v2),
         "Vì cả hai vận tốc đều là số dương nên cả hai ca nô cùng đi theo chiều từ $C$ đến $B$."),
        ("Vận tốc $%s\\text{ km/h}$ có nghĩa là ca nô chạy về phía $B$" % v3,
         "Sai vì theo quy ước, số âm biểu thị chiều ngược lại (từ $C$ về phía $A$).")
    ]
    list_th = [
        ("\\True Nếu vận tốc hai ca nô là $%s\\text{ km/h}$ và $%s\\text{ km/h}$ thì sau $%s$ giờ chúng cách nhau $%s\\text{ km}$" % (v1, v2, t, (v1 - v2) * t),
         "Sau $%s$ giờ, tọa độ hai ca nô là $%s$ và $%s$ (km), khoảng cách giữa chúng là $%s - %s = %s\\text{ km}$." % (t, v1 * t, v2 * t, v1 * t, v2 * t, (v1 - v2) * t)),
        ("Nếu hai ca nô đi cùng chiều với vận tốc $%s\\text{ km/h}$ và $%s\\text{ km/h}$ thì sau $%s$ giờ khoảng cách là $%s\\text{ km}$" % (v1, v2, t, (v1 + v2) * t),
         "Sai vì đi cùng chiều nên khoảng cách là hiệu quãng đường: $%s - %s = %s\\text{ km}$." % (v1 * t, v2 * t, (v1 - v2) * t))
    ]
    list_vd = [
        ("\\True Nếu vận tốc hai ca nô là $%s\\text{ km/h}$ và $%s\\text{ km/h}$ thì sau $%s$ giờ chúng cách nhau $%s\\text{ km}$" % (v1, v3, t, (v1 - v3) * t),
         "Sau $%s$ giờ, ca nô thứ nhất ở vị trí $+%s\\text{ km}$, ca nô thứ hai ở vị trí $%s\\text{ km}$, nên khoảng cách là $%s - (%s) = %s\\text{ km}$." % (t, v1 * t, v3 * t, v1 * t, v3 * t, (v1 - v3) * t)),
        ("Nếu hai ca nô có vận tốc $%s\\text{ km/h}$ và $%s\\text{ km/h}$ thì khoảng cách sau $%s$ giờ là $%s\\text{ km}$" % (v1, v3, t, (v1 + v3) * t),
         "Sai vì hai ca nô đi ngược chiều nhau nên khoảng cách phải lấy hiệu tọa độ $%s - (%s) = %s\\text{ km}$." % (v1 * t, v3 * t, (v1 - v3) * t))
    ]
    list_vdc = [
        ("\\True Nếu ca nô I đi về phía $B$ với vận tốc $%s\\text{ km/h}$ và ca nô II đi về phía $A$ với vận tốc đối lại ($-%s\\text{ km/h}$) thì sau $%s$ giờ chúng cách nhau $%s\\text{ km}$" % (v1, v1, t, 2 * v1 * t),
         "Hai ca nô nằm đối xứng qua $C$, khoảng cách là $%s - (-%s) = %s\\text{ km}$." % (v1 * t, v1 * t, 2 * v1 * t)),
        ("Sau $%s$ giờ chạy với vận tốc $%s\\text{ km/h}$, ca nô đi được đoạn đường ngắn hơn trường hợp chạy $%s\\text{ km/h}$" % (t, v3, v2) if -v3 > v2 else ("Tổng hai tọa độ khi chạy $%s\\text{ km/h}$ và $%s\\text{ km/h}$ sau $%s$ giờ bằng $0$" % (v1, v3, t)),
         "Sai: độ dài quãng đường là $|v| \\cdot t$ ($%s > %s$)." % (-v3 * t, v2 * t) if -v3 > v2 else ("Sai vì $(%s) + (%s) = %s \\neq 0$." % (v1 * t, v3 * t, (v1 + v3) * t)))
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
