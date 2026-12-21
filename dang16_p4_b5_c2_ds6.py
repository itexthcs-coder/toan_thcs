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

def bt_dang16_p4_b5_c2_ds6(self):
    t1, t2, t3 = random.choice([(15, 9, 10), (12, 15, 20), (10, 12, 15), (15, 18, 30)])
    L = lcm3(t1, t2, t3)
    h0, m0 = random.choice([(10, 35), (8, 15), (9, 20)])
    start_min = h0 * 60 + m0
    end_min = start_min + 6 * 60
    times = []
    cur = start_min + L
    while cur <= end_min:
        times.append("%s giờ %02d phút" % (cur // 60, cur % 60))
        cur += L
    end_h_str = "%s giờ %02d phút" % (end_min // 60, end_min % 60)
    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|}\n"
        "\\hline\n"
        "\\textbf{Tuyến xe} & \\textbf{Thời gian mỗi chuyến} \\\\\n"
        "\\hline\n"
        "Xe 16 & $%s$ phút/chuyến \\\\\n"
        "\\hline\n"
        "Xe 34 & $%s$ phút/chuyến \\\\\n"
        "\\hline\n"
        "Xe 30 & $%s$ phút/chuyến \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
    ) % (t1, t2, t3)
    noidungcauhoi = (
        "Lịch xuất bến của ba tuyến xe buýt tại một bến xe được ghi ở bảng sau:\n" + tbl +
        "Giả sử cả ba xe cùng xuất bến lần đầu lúc $%s$ giờ $%02d$ phút.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hỏi sau ít nhất bao nhiêu phút thì cả ba xe buýt này lại cùng xuất bến một lần tiếp theo?\n"
        "\\item Liệt kê tất cả các thời điểm (từ sau $%s$ giờ $%02d$ phút đến %s) mà cả ba xe lại cùng xuất bến một lúc.\n"
        "\\end{enumEX}"
        % (h0, m0, h0, m0, end_h_str)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Gọi khoảng thời gian ngắn nhất để ba xe cùng xuất bến lần tiếp theo là $x$ (phút, $x \\in \\mathbb{N}^*$).\\\\"
        "Vì $x$ chia hết cho cả $%s, %s, %s$ và nhỏ nhất khác $0$ nên $x = \\text{BCNN}(%s, %s, %s)$.\\\\"
        "Phân tích ra thừa số nguyên tố tìm được $\\text{BCNN}(%s, %s, %s) = %s$ (phút).\n"
        "\\item Cứ sau mỗi $%s$ phút (tức $%s$ giờ $%s$ phút), ba xe lại cùng xuất bến một lần.\\\\"
        "Cộng lần lượt $%s$ phút kể từ $%s$ giờ $%02d$ phút cho đến %s, các thời điểm ba xe cùng xuất bến là: %s.\n"
        "\\end{enumEX}"
        % (t1, t2, t3, t1, t2, t3, t1, t2, t3, L, L, L // 60, L % 60, L, h0, m0, end_h_str, ", ".join(times))
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
