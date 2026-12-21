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

def bt_dang10_p4_b5_c2_ds6(self):
    pairs = random.sample([(12, 18), (34, 51), (15, 28), (24, 36), (120, 70), (18, 45)], 4)
    rows_g_q = []
    rows_l_q = []
    rows_prod_q = []
    rows_ab_q = []
    rows_g_a = []
    rows_l_a = []
    rows_prod_a = []
    rows_ab_a = []
    for idx, (a, b) in enumerate(pairs):
        g = math.gcd(a, b)
        L = lcm2(a, b)
        p = a * b
        if idx == 0:
            rows_g_q.append("$%s$" % g)
            rows_l_q.append("$%s$" % L)
            rows_prod_q.append("$%s$" % p)
            rows_ab_q.append("$%s$" % p)
        else:
            rows_g_q.append("?")
            rows_l_q.append("?")
            rows_prod_q.append("?")
            rows_ab_q.append("?")
        rows_g_a.append("$%s$" % g)
        rows_l_a.append("$%s$" % L)
        rows_prod_a.append("$%s$" % p)
        rows_ab_a.append("$%s$" % p)
    tbl_q = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|c|c|c|}\n"
        "\\hline\n"
        "$a$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "$b$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "$\\text{ƯCLN}(a, b)$ & %s \\\\\n"
        "\\hline\n"
        "$\\text{BCNN}(a, b)$ & %s \\\\\n"
        "\\hline\n"
        "$\\text{ƯCLN}(a, b) \\cdot \\text{BCNN}(a, b)$ & %s \\\\\n"
        "\\hline\n"
        "$a \\cdot b$ & %s \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
    ) % (pairs[0][0], pairs[1][0], pairs[2][0], pairs[3][0],
         pairs[0][1], pairs[1][1], pairs[2][1], pairs[3][1],
         " & ".join(rows_g_q), " & ".join(rows_l_q), " & ".join(rows_prod_q), " & ".join(rows_ab_q))
    tbl_a = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|c|c|c|}\n"
        "\\hline\n"
        "$a$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "$b$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "$\\text{ƯCLN}(a, b)$ & %s \\\\\n"
        "\\hline\n"
        "$\\text{BCNN}(a, b)$ & %s \\\\\n"
        "\\hline\n"
        "$\\text{ƯCLN}(a, b) \\cdot \\text{BCNN}(a, b)$ & %s \\\\\n"
        "\\hline\n"
        "$a \\cdot b$ & %s \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
    ) % (pairs[0][0], pairs[1][0], pairs[2][0], pairs[3][0],
         pairs[0][1], pairs[1][1], pairs[2][1], pairs[3][1],
         " & ".join(rows_g_a), " & ".join(rows_l_a), " & ".join(rows_prod_a), " & ".join(rows_ab_a))
    noidungcauhoi = (
        "Cho bảng giá trị sau:\n" + tbl_q +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm các số thích hợp thay vào dấu $?$ trong bảng trên.\n"
        "\\item So sánh hai hàng cuối cùng và rút ra kết luận về mối liên hệ giữa $\\text{ƯCLN}(a, b)$, $\\text{BCNN}(a, b)$ với $a \\cdot b$.\n"
        "\\end{enumEX}"
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bảng sau khi điền đầy đủ:\n" + tbl_a +
        "\\item Quan sát hai hàng cuối, trong cả bốn trường hợp ta đều thấy $\\text{ƯCLN}(a, b) \\cdot \\text{BCNN}(a, b) = a \\cdot b$.\\\\"
        "Kết luận: Với hai số tự nhiên $a, b$ khác $0$, tích giữa ước chung lớn nhất và bội chung nhỏ nhất của chúng luôn bằng tích $a \\cdot b$.\n"
        "\\end{enumEX}"
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
