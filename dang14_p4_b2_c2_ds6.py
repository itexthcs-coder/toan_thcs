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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang14_p4_b2_c2_ds6(self):
    # Smallest and largest 4-digit numbers with distinct digits divisible by both 5 and 9!
    # Wait: let's parameterize by fixed thousands digit or general 3-digit / 4-digit!
    # Parameterize: 3-digit numbers with distinct digits divisible by both 2 and 9 (with hundreds digit >= k or <= k):
    # Even cleaner: 3-digit numbers with distinct digits divisible by 5 and 9!
    # Or parameterized 4-digit numbers with first digit k in {1..7}, distinct digits, divisible by 2, 5, and 9!
    k = random.randint(1, 7)
    # Unit digit MUST be 0 (since div by 2 and 5). Thousands = k. Remaining 2 digits a, b distinct from 0 and k, with k+a+b div by 9!
    valid_nums = []
    for a in range(1, 10):
        if a == k:
            continue
        for b in range(1, 10):
            if b == k or b == a:
                continue
            if (k + a + b) % 9 == 0:
                valid_nums.append(k * 1000 + a * 100 + b * 10)
    min_v = min(valid_nums)
    max_v = max(valid_nums)
    diff_v = max_v - min_v

    noidungcauhoi = (
        "Xét các số tự nhiên có bốn chữ số khác nhau dạng $\\overline{%sabc}$ chia hết cho cả $2$, $5$ và $9$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm số nhỏ nhất và số lớn nhất trong các số trên.\n"
        "\\item Tính hiệu giữa số lớn nhất và số nhỏ nhất vừa tìm được, rồi kiểm tra xem hiệu đó có chia hết cho $9$ hay không.\n"
        "\\end{enumEX}"
        % (k)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $\\overline{%sabc}$ chia hết cho cả $2$ và $5$ nên $c = 0$.\\\\\n"
        "Vì bốn chữ số đôi một khác nhau nên $a, b \\in \\{1; 2; \\dots; 9\\} \\setminus \\{%s\\}$ và $a \\neq b$, đồng thời $(%s + a + b) \\vdots 9$.\\\\\n"
        "- Để số nhỏ nhất: chọn $a$ nhỏ nhất có thể để tìm được $b$ tương ứng thỏa mãn điều kiện khác nhau, ta được số nhỏ nhất là $%s$.\\\\\n"
        "- Để số lớn nhất: chọn $a$ lớn nhất có thể, ta được số lớn nhất là $%s$.\n"
        "\\item Hiệu giữa hai số là: $%s - %s = %s$.\\\\\n"
        "Vì cả hai số đều chia hết cho $9$ nên hiệu $%s$ cũng chia hết cho $9$ (thật vậy, tổng các chữ số của $%s$ bằng $%s \\vdots 9$).\n"
        "\\end{enumEX}"
        % (k, k, k, fmt_int_space(min_v), fmt_int_space(max_v), fmt_int_space(max_v), fmt_int_space(min_v), fmt_int_space(diff_v), fmt_int_space(diff_v), fmt_int_space(diff_v), sum(int(ch) for ch in str(diff_v)))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
