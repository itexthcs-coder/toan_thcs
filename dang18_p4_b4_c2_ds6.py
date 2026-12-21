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

def bt_dang18_p4_b4_c2_ds6(self):
    p = random.choice([14, 18, 21, 24, 28])
    d1, d2, d3, d4 = random.sample([2, 3, 4, 5, 7], 4)
    while math.gcd(math.gcd(d1, d2), math.gcd(d3, d4)) != 1:
        d1, d2, d3, d4 = random.sample([2, 3, 4, 5, 7], 4)
    m1, m2, m3, m4 = p * d1, p * d2, p * d3, p * d4
    cands = [x for x in get_divs(p) if x > 2]
    price = cands[-1]
    total_money = m1 + m2 + m3 + m4
    total_students = total_money // price
    low = total_students - 4
    high = total_students + 4
    valid_prices = [v for v in cands if low < total_money // v < high]
    while len(valid_prices) != 1:
        p = random.choice([14, 18, 21, 24, 28])
        cands = [x for x in get_divs(p) if x > 2]
        m1, m2, m3, m4 = p * d1, p * d2, p * d3, p * d4
        price = cands[-1]
        total_money = m1 + m2 + m3 + m4
        total_students = total_money // price
        low = total_students - 4
        high = total_students + 4
        valid_prices = [v for v in cands if low < total_money // v < high]
    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|}\n"
        "\\hline\n"
        "\\textbf{Ngày} & \\textbf{Số tiền đóng (nghìn đồng)} \\\\\n"
        "\\hline\n"
        "Thứ Hai & $%s$ \\\\\n"
        "\\hline\n"
        "Thứ Ba & $%s$ \\\\\n"
        "\\hline\n"
        "Thứ Tư & $%s$ \\\\\n"
        "\\hline\n"
        "Thứ Năm & $%s$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
    ) % (m1, m2, m3, m4)
    noidungcauhoi = (
        "Cô Lan tổ chức cho học sinh đi tham quan Bảo tàng Dân tộc học. Mỗi học sinh đóng tiền mua một vé với giá tiền là một số nguyên nghìn đồng lớn hơn $2$ nghìn đồng. Số tiền cô Lan thu được từng ngày ghi lại ở bảng sau:\n" + tbl +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hỏi giá tiền mua một vé (đơn vị nghìn đồng) có thể nhận những giá trị nào?\n"
        "\\item Biết tổng số học sinh tham gia chuyến đi nằm trong khoảng từ $%s$ đến $%s$ em, hãy tìm chính xác giá vé và số học sinh tham gia.\n"
        "\\end{enumEX}"
        % (low, high)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Gọi giá tiền một vé là $x$ (nghìn đồng, $x \\in \\mathbb{N}^*, x > 2$).\\\\"
        "Vì mỗi ngày học sinh mua nguyên số vé nên số tiền thu được từng ngày đều chia hết cho $x$, tức là $x \\in \\text{ƯC}(%s, %s, %s, %s)$.\\\\"
        "Ta có $\\text{ƯCLN}(%s, %s, %s, %s) = %s$, suy ra $\\text{ƯC}(%s, %s, %s, %s) = \\{%s\\}$.\\\\"
        "Vì $x > 2$ nên giá vé có thể là $x \\in \\{%s\\}$ (nghìn đồng).\n"
        "\\item Tổng số tiền thu được trong bốn ngày là $%s + %s + %s + %s = %s$ (nghìn đồng).\\\\"
        "Thử từng giá trị của $x$:\\\\"
        "Chỉ với $x = %s$ nghìn đồng thì số học sinh là $%s : %s = %s$ (học sinh), thỏa mãn điều kiện nằm trong khoảng từ $%s$ đến $%s$ em.\\\\"
        "Vậy giá mỗi vé là $%s$ nghìn đồng và có $%s$ học sinh tham gia.\n"
        "\\end{enumEX}"
        % (m1, m2, m3, m4, m1, m2, m3, m4, p, m1, m2, m3, m4, "; ".join(str(v) for v in get_divs(p)),
           "; ".join(str(v) for v in cands), m1, m2, m3, m4, total_money,
           price, total_money, price, total_students, low, high, price, total_students)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
