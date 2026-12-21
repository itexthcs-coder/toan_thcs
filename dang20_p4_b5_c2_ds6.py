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

def bt_dang20_p4_b5_c2_ds6(self):
    rong, dai = random.choice([(12, 18), (15, 20), (12, 20), (18, 24), (10, 15)])
    L = lcm2(rong, dai)
    nx, ny = L // dai, L // rong
    bricks = nx * ny
    area = L * L
    price = random.choice([5, 6, 8, 10])
    cost = bricks * price
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,3.6);\n"
        "\\coordinate (B) at (3.6,3.6);\n"
        "\\coordinate (C) at (3.6,0);\n"
        "\\coordinate (D) at (0,0);\n"
        "\\draw[line width=1pt] (D)--(C)--(B)--(A)--cycle;\n"
        "\\draw[line width=1pt] (0,2.7) rectangle (1.2,3.6);\n"
        "\\draw[line width=1pt, dashed] (1.2,0)--(1.2,3.6) (2.4,0)--(2.4,3.6);\n"
        "\\draw[line width=1pt, dashed] (0,0.9)--(3.6,0.9) (0,1.8)--(3.6,1.8) (1.2,2.7)--(3.6,2.7);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[above right] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[below left] {$D$};\n"
        "\\draw[<->, line width=1pt] (0,4.0)--(1.2,4.0) node[midway, above] {$%s\\text{ cm}$};\n"
        "\\draw[<->, line width=1pt] (-0.45,2.7)--(-0.45,3.6) node[midway, left] {$%s\\text{ cm}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (dai, rong)
    noidungcauhoi = (
        "Một người thợ dùng các viên gạch hình chữ nhật giống nhau có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$ ghép khít cạnh nhau theo cùng một chiều để lát thành một mảng tường hình vuông $ABCD$ nhỏ nhất (không cắt gạch).\n" % (dai, rong) + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm độ dài cạnh và diện tích của mảng tường hình vuông nhỏ nhất đó.\n"
        "\\item Tính số viên gạch ít nhất cần dùng và tổng chi phí mua gạch biết mỗi viên gạch có giá $%s$ nghìn đồng.\n"
        "\\end{enumEX}"
        % price
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Gọi cạnh hình vuông nhỏ nhất là $x$ ($\\text{cm}, x \\in \\mathbb{N}^*$). Vì ghép khít theo chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$ nên $x \\in \\text{BC}(%s, %s)$ và $x$ nhỏ nhất khác $0$.\\\\"
        "Do đó $x = \\text{BCNN}(%s, %s) = %s\\text{ (cm)}$.\\\\"
        "Diện tích hình vuông là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n"
        "\\item Dọc theo một cạnh hình vuông cần $%s : %s = %s$ viên theo chiều dài và $%s : %s = %s$ viên theo chiều rộng.\\\\"
        "Số viên gạch ít nhất cần dùng là $%s \\cdot %s = %s$ (viên).\\\\"
        "Tổng chi phí mua gạch là $%s \\cdot %s = %s$ (nghìn đồng).\n"
        "\\end{enumEX}"
        % (dai, rong, dai, rong, dai, rong, L, L, L, area,
           L, dai, nx, L, rong, ny, nx, ny, bricks, bricks, price, cost)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
