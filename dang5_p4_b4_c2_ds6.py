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

def col_steps(n):
    steps = []
    temp = n
    p = 2
    while p * p <= temp:
        while temp % p == 0:
            steps.append((temp, p))
            temp //= p
        p += 1
    if temp > 1:
        steps.append((temp, temp))
    return steps

def bt_dang5_p4_b4_c2_ds6(self):
    f1 = (random.choice([7, 11, 13, 17]), random.choice([24, 30, 36]))
    while math.gcd(f1[0], f1[1]) != 1:
        f1 = (random.choice([7, 11, 13, 17]), random.choice([24, 30, 36]))
    k2 = random.choice([6, 9, 12, 15])
    p2, q2 = random.choice([(3, 5), (2, 7), (4, 9), (5, 8)])
    f2 = (p2 * k2, q2 * k2)
    k3 = random.choice([5, 8, 10])
    p3, q3 = random.choice([(3, 4), (5, 7), (4, 7)])
    f3 = (p3 * k3, q3 * k3)
    f4 = random.choice([(19, 45), (23, 81), (17, 42)])
    noidungcauhoi = (
        "Cho các phân số sau: $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Những phân số nào đã là phân số tối giản? Giải thích.\n"
        "\\item Với các phân số chưa tối giản, hãy tìm $\\text{ƯCLN}$ của tử và mẫu rồi rút gọn về phân số tối giản.\n"
        "\\end{enumEX}"
        % (f1[0], f1[1], f2[0], f2[1], f3[0], f3[1], f4[0], f4[1])
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta có $\\text{ƯCLN}(%s, %s) = 1$ và $\\text{ƯCLN}(%s, %s) = 1$ nên hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ là các phân số tối giản.\\\\"
        "Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ chưa tối giản vì tử và mẫu có ước chung lớn hơn $1$.\n"
        "\\item Rút gọn các phân số chưa tối giản:\\\\"
        "- Với $\\dfrac{%s}{%s}$: có $\\text{ƯCLN}(%s, %s) = %s$, suy ra $\\dfrac{%s}{%s} = \\dfrac{%s : %s}{%s : %s} = \\dfrac{%s}{%s}$.\\\\"
        "- Với $\\dfrac{%s}{%s}$: có $\\text{ƯCLN}(%s, %s) = %s$, suy ra $\\dfrac{%s}{%s} = \\dfrac{%s : %s}{%s : %s} = \\dfrac{%s}{%s}$.\n"
        "\\end{enumEX}"
        % (f1[0], f1[1], f4[0], f4[1], f1[0], f1[1], f4[0], f4[1],
           f2[0], f2[1], f3[0], f3[1],
           f2[0], f2[1], f2[0], f2[1], k2, f2[0], f2[1], f2[0], k2, f2[1], k2, p2, q2,
           f3[0], f3[1], f3[0], f3[1], k3, f3[0], f3[1], f3[0], k3, f3[1], k3, p3, q3)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
