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

def bt_dang12_p4_b5_c2_ds6(self):
    p, q = sorted(random.sample([2, 3, 5, 7], 2))
    e2 = random.choice([1, 2])
    a_exp = e2 + random.choice([1, 2])
    b_exp = random.choice([1, 2])
    e1 = b_exp + random.choice([1, 2])
    g_d = {p: e2, q: b_exp}
    l_d = {p: a_exp, q: e1}
    A = (p ** a_exp) * (q ** e1)
    B = (p ** e2) * (q ** b_exp)
    noidungcauhoi = (
        "Biết hai số $A = %s^{a} \\cdot %s^{%s}$ và $B = %s^{%s} \\cdot %s^{b}$ ($a, b \\in \\mathbb{N}^*$) có $\\text{ƯCLN}(A, B) = %s$ và $\\text{BCNN}(A, B) = %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm các số tự nhiên $a$ và $b$.\n"
        "\\item Tính giá trị cụ thể của $A$ và $B$, rồi rút gọn phân số $\\dfrac{B}{A}$ về phân số tối giản.\n"
        "\\end{enumEX}"
        % (p, q, e1, p, e2, q, fmt_pf(g_d), fmt_pf(l_d))
    )
    fr = Fraction(B, A)
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $\\text{BCNN}(A, B)$ lấy số mũ lớn nhất của $%s$ là $%s > %s$ nên $a = %s$.\\\\"
        "Vì $\\text{ƯCLN}(A, B)$ lấy số mũ nhỏ nhất của $%s$ là $%s < %s$ nên $b = %s$.\n"
        "\\item Thay $a = %s, b = %s$ ta tính được:\\\\"
        "$A = %s^{%s} \\cdot %s^{%s} = %s$; $B = %s^{%s} \\cdot %s^{%s} = %s$.\\\\"
        "Ta có $\\text{ƯCLN}(A, B) = %s = %s$, suy ra $\\dfrac{B}{A} = \\dfrac{%s}{%s} = %s$.\n"
        "\\end{enumEX}"
        % (p, a_exp, e2, a_exp, q, b_exp, e1, b_exp,
           a_exp, b_exp, p, a_exp, q, e1, A, p, e2, q, b_exp, B,
           fmt_pf(g_d), (p ** e2) * (q ** b_exp), B, A, fmt_num(fr))
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
