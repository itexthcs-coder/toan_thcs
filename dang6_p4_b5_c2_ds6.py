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

def bt_dang6_p4_b5_c2_ds6(self):
    q1, q2, q3 = random.choice([(12, 16, 8), (15, 9, 10), (12, 18, 8), (14, 21, 6), (20, 15, 12)])
    p1 = 7 if math.gcd(7, q1) == 1 else 5
    p2 = 4 if math.gcd(4, q2) == 1 else 5
    p3 = 1 if math.gcd(1, q3) == 1 else 3
    fr1, fr2, fr3 = Fraction(p1, q1), Fraction(p2, q2), Fraction(p3, q3)
    sum12 = fr1 + fr2
    if fr1 <= fr2:
        fr1, fr2 = fr2, fr1
        p1, q1, p2, q2 = fr1.numerator, fr1.denominator, fr2.numerator, fr2.denominator
    expr_a = fr1 + fr2
    # Ensure expr_b positive: add or subtract nicely
    if fr1 - fr2 + fr3 > 0:
        expr_b = fr1 - fr2 + fr3
        op_b = "-"
        op_b2 = "+"
    else:
        expr_b = fr1 + fr2 - fr3
        op_b = "+"
        op_b2 = "-"
    L12 = lcm2(q1, q2)
    L123 = lcm3(q1, q2, q3)
    noidungcauhoi = (
        "Thực hiện các phép tính sau rồi rút gọn kết quả về phân số tối giản:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $A = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$.\n"
        "\\item $B = \\dfrac{%s}{%s} %s \\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.\n"
        "\\end{enumEX}"
        % (p1, q1, p2, q2, p1, q1, op_b, p2, q2, op_b2, p3, q3)
    )
    t_a = p1 * (L12 // q1) + p2 * (L12 // q2)
    t_b1, t_b2, t_b3 = p1 * (L123 // q1), p2 * (L123 // q2), p3 * (L123 // q3)
    top_b = t_b1 - t_b2 + t_b3 if op_b == "-" else t_b1 + t_b2 - t_b3
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Chọn mẫu chung là $\\text{BCNN}(%s, %s) = %s$:\\\\"
        "$A = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s$.\n"
        "\\item Chọn mẫu chung là $\\text{BCNN}(%s, %s, %s) = %s$:\\\\"
        "$B = \\dfrac{%s}{%s} %s \\dfrac{%s}{%s} %s \\dfrac{%s}{%s} = \\dfrac{%s}{%s} %s \\dfrac{%s}{%s} %s \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s$.\n"
        "\\end{enumEX}"
        % (q1, q2, L12, p1, q1, p2, q2, p1 * (L12 // q1), L12, p2 * (L12 // q2), L12, t_a, L12, fmt_num(expr_a),
           q1, q2, q3, L123, p1, q1, op_b, p2, q2, op_b2, p3, q3,
           t_b1, L123, op_b, t_b2, L123, op_b2, t_b3, L123, top_b, L123, fmt_num(expr_b))
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
