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

def bt_dang16_p4_b4_c2_ds6(self):
    d = random.choice([12, 16, 18, 20, 24])
    k1, k2, k3 = random.choice([(2, 3, 5), (3, 4, 5), (2, 5, 7)])
    a, b, c = d * k1, d * k2, d * k3
    divs = get_divs(d)
    gt2_divs = [x for x in divs if x > 2]
    total_bars = k1 + k2 + k3
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,2.4) rectangle (3.2,2.85);\n"
        "\\draw[line width=1pt] (0,1.2) rectangle (4.6,1.65);\n"
        "\\draw[line width=1pt] (0,0) rectangle (6.2,0.45);\n"
        "\\draw[<->, line width=1pt] (0,3.05)--(3.2,3.05) node[midway, above] {$%s\\text{ dm}$};\n"
        "\\draw[<->, line width=1pt] (0,1.85)--(4.6,1.85) node[midway, above] {$%s\\text{ dm}$};\n"
        "\\draw[<->, line width=1pt] (0,0.65)--(6.2,0.65) node[midway, above] {$%s\\text{ dm}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (a, b, c)
    noidungcauhoi = (
        "Một xưởng mộc có ba tấm gỗ dài $%s\\text{ dm}$, $%s\\text{ dm}$ và $%s\\text{ dm}$. Người thợ muốn cắt cả ba tấm gỗ đó thành các thanh gỗ có cùng độ dài $x\\text{ dm}$ ($x \\in \\mathbb{N}^*$) mà không để thừa mẩu gỗ nào.\n" % (a, b, c) + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Biết độ dài mỗi thanh gỗ cần lớn hơn $2\\text{ dm}$, tìm tất cả các giá trị có thể của $x$.\n"
        "\\item Để số thanh gỗ cắt được là ít nhất thì mỗi thanh gỗ dài bao nhiêu đề-xi-mét và tổng cộng thu được bao nhiêu thanh gỗ?\n"
        "\\end{enumEX}"
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Để cắt hết ba tấm gỗ thành các thanh bằng nhau dài $x\\text{ dm}$ thì $x \\in \\text{ƯC}(%s, %s, %s)$.\\\\"
        "Phân tích ra thừa số nguyên tố ta tìm được $\\text{ƯCLN}(%s, %s, %s) = %s$.\\\\"
        "Suy ra $\\text{ƯC}(%s, %s, %s) = \\{%s\\}$.\\\\"
        "Vì $x > 2$ nên các giá trị có thể của $x$ là $%s$ (đơn vị $\\text{dm}$).\n"
        "\\item Để số thanh gỗ ít nhất thì độ dài $x$ phải lớn nhất, tức là $x = \\text{ƯCLN}(%s, %s, %s) = %s\\text{ (dm)}$.\\\\"
        "Khi đó số thanh gỗ cắt được lần lượt là $%s : %s = %s$ (thanh), $%s : %s = %s$ (thanh) và $%s : %s = %s$ (thanh).\\\\"
        "Tổng số thanh gỗ thu được là $%s + %s + %s = %s$ (thanh).\n"
        "\\end{enumEX}"
        % (a, b, c, a, b, c, d, a, b, c, "; ".join(str(x) for x in divs),
           "; ".join(str(x) for x in gt2_divs),
           a, b, c, d, a, d, k1, b, d, k2, c, d, k3, k1, k2, k3, total_bars)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
