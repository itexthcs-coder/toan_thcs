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

def get_divs(n):
    return [i for i in range(1, n + 1) if n % i == 0]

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

def bt_dang19_p2_b4_c2_ds6(self):
    g = random.choice([4, 6, 8, 9, 10, 12])
    k1, k2, k3 = random.choice([(6, 7, 9), (5, 7, 8), (6, 8, 11), (5, 6, 9)])
    if math.gcd(math.gcd(k1, k2), k3) != 1:
        k1, k2, k3 = (5, 7, 8)
    a, b, c = g * k1, g * k2, g * k3
    divs = get_divs(g)
    noidungcauhoi = "Một đại đội bộ binh có ba trung đội: trung đội I có $%s$ chiến sĩ, trung đội II có $%s$ chiến sĩ, trung đội III có $%s$ chiến sĩ. Trong cuộc diễu binh, cả ba trung đội phải xếp thành các hàng dọc đều nhau mà không có chiến sĩ nào bị lẻ hàng." % (a, b, c)
    list_nb = [
        ("\\True Số hàng dọc xếp được phải là ước chung của $%s, %s$ và $%s$" % (a, b, c),
         "Vì cả ba trung đội xếp thành các hàng dọc đều nhau không lẻ hàng nên số hàng dọc là ước chung của $%s, %s, %s$." % (a, b, c)),
        ("Cả ba trung đội có thể xếp được nhiều hơn $%s$ hàng dọc" % g,
         "Sai vì số hàng dọc tối đa không vượt quá $\\text{ƯCLN}(%s, %s, %s) = %s$." % (a, b, c, g))
    ]
    list_th = [
        ("\\True Có thể xếp được nhiều nhất $%s$ hàng dọc" % g,
         "Phân tích ra thừa số nguyên tố tìm được $\\text{ƯCLN}(%s, %s, %s) = %s$, nên xếp được nhiều nhất $%s$ hàng dọc." % (a, b, c, g, g)),
        ("Có tất cả $%s$ cách chọn số hàng dọc thỏa mãn bài toán" % (len(divs) + 2),
         "Sai vì tập hợp $\\text{ƯC}(%s, %s, %s) = \\{%s\\}$ chỉ có $%s$ cách chọn." % (a, b, c, "; ".join(str(x) for x in divs), len(divs)))
    ]
    list_vd = [
        ("\\True Khi xếp thành $%s$ hàng dọc thì mỗi hàng dọc có đúng $%s$ chiến sĩ" % (g, k1 + k2 + k3),
         "Mỗi hàng dọc gồm $%s$ chiến sĩ trung đội I, $%s$ chiến sĩ trung đội II và $%s$ chiến sĩ trung đội III, tổng cộng $%s + %s + %s = %s$ chiến sĩ." % (k1, k2, k3, k1, k2, k3, k1 + k2 + k3)),
        ("Khi xếp nhiều hàng dọc nhất thì trung đội III có $%s$ chiến sĩ trong mỗi hàng" % k1,
         "Sai vì số chiến sĩ trung đội III ở mỗi hàng là $%s : %s = %s$ người." % (c, g, k3))
    ]
    list_vdc = [
        ("\\True Nếu xếp thành $%s$ hàng dọc thì trung đội I có $%s$ chiến sĩ ở mỗi hàng" % (divs[1], a // divs[1]),
         "Khi xếp thành $%s$ hàng dọc, mỗi hàng của trung đội I có $%s : %s = %s$ chiến sĩ." % (divs[1], a, divs[1], a // divs[1])),
        ("Tổng số chiến sĩ của cả ba trung đội không chia hết cho $%s$" % g,
         "Sai vì cả $%s, %s, %s$ đều chia hết cho $%s$ nên tổng của chúng là $%s$ cũng chia hết cho $%s$." % (a, b, c, g, a + b + c, g))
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
