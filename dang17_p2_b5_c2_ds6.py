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

def bt_dang17_p2_b5_c2_ds6(self):
    t1, t2, t3 = random.choice([(6, 8, 10), (6, 8, 12), (9, 10, 15), (8, 12, 15), (6, 9, 15)])
    L = lcm3(t1, t2, t3)
    h0 = random.choice([6, 7, 8, 10])
    m0 = random.choice([15, 20, 30])
    add_m, rem_s = L // 60, L % 60
    # Wait: use minutes if t is in minutes? Let's make t in minutes for bus/lights? No, in B12.pdf: lamps in seconds (6,8,10 -> 120s = 2 min) OR buses in minutes (15, 9, 10 -> 90 min). Let's keep all t in seconds with L = 120, 180, or 360 so L % 60 == 0!
    t1, t2, t3 = random.choice([(6, 8, 10), (6, 9, 10), (8, 10, 12), (10, 12, 15), (12, 15, 18)])
    L = lcm3(t1, t2, t3)
    # Wait: (6,9,10)->90s, (10,12,15)->60s, (8,10,12)->120s, (12,15,18)->180s. Let's pick multiples of 60 so L in minutes is integer!
    t1, t2, t3 = random.choice([(6, 8, 10), (8, 10, 12), (10, 12, 15), (12, 15, 18), (6, 12, 15)])
    L = lcm3(t1, t2, t3)
    mins = L // 60
    noidungcauhoi = "Có ba loại đèn trang trí phát sáng cùng lúc vào lúc $%s$ giờ $%s$ phút. Đèn thứ nhất cứ $%s$ giây phát sáng một lần, đèn thứ hai cứ $%s$ giây phát sáng một lần và đèn thứ ba cứ $%s$ giây phát sáng một lần." % (h0, m0, t1, t2, t3)
    list_nb = [
        ("\\True Thời gian (tính theo giây) kể từ lúc đầu đến lần phát sáng cùng nhau tiếp theo là $\\text{BCNN}(%s, %s, %s)$" % (t1, t2, t3),
         "Gọi $x$ (giây) là thời gian đến lần cùng phát sáng tiếp theo; vì $x$ nhỏ nhất khác $0$ chia hết cho $%s, %s, %s$ nên $x = \\text{BCNN}(%s, %s, %s)$." % (t1, t2, t3, t1, t2, t3)),
        ("Ba đèn sẽ cùng phát sáng lại sau đúng $%s$ giây" % (t1 + t2 + t3),
         "Sai vì $%s$ không chia hết cho $%s, %s, %s$." % (t1 + t2 + t3, t1, t2, t3))
    ]
    list_th = [
        ("\\True Sau đúng $%s$ giây (tức $%s$ phút), ba đèn lại phát sáng cùng nhau lần tiếp theo" % (L, mins),
         "Ta có $\\text{BCNN}(%s, %s, %s) = %s$ (giây) $= %s$ phút." % (t1, t2, t3, L, mins)),
        ("Giá trị của $\\text{BCNN}(%s, %s, %s)$ là $%s$ giây" % (t1, t2, t3, 2 * L),
         "Sai vì $\\text{BCNN}(%s, %s, %s) = %s$ giây." % (t1, t2, t3, L))
    ]
    list_vd = [
        ("\\True Thời điểm ba đèn cùng phát sáng lần kế tiếp là $%s$ giờ $%s$ phút" % (h0, m0 + mins),
         "Cộng thêm $%s$ phút vào lúc $%s$ giờ $%s$ phút ta được $%s$ giờ $%s$ phút." % (mins, h0, m0, h0, m0 + mins)),
        ("Đến thời điểm $%s$ giờ $%s$ phút, đèn thứ nhất đã phát sáng được đúng $%s$ lần (không kể lần đầu)" % (h0, m0 + mins, L // t2),
         "Sai vì số lần phát sáng thêm của đèn thứ nhất là $%s : %s = %s$ lần." % (L, t1, L // t1))
    ]
    list_vdc = [
        ("\\True Từ $%s$ giờ $%s$ phút đến $%s$ giờ $%s$ phút (không tính lần đầu), cả ba đèn cùng phát sáng với nhau $3$ lần" % (h0, m0, h0, m0 + 3 * mins),
         "Cứ mỗi $%s$ phút chúng lại cùng phát sáng, nên trong $%s$ phút tiếp theo chúng cùng phát sáng $3$ lần vào các mốc $+%s, +%s, +%s$ phút." % (mins, 3 * mins, mins, 2 * mins, 3 * mins)),
        ("Vào thời điểm sau lần đầu $%s$ giây, cả ba đèn cũng phát sáng cùng nhau" % (L + t1),
         "Sai vì $%s$ không chia hết cho $%s$." % (L + t1, t2))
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
