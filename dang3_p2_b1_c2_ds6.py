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

def bt_dang3_p2_b1_c2_ds6(self):
    b = random.randint(6, 9)
    low = b * random.randint(2, 3)
    high = b * random.randint(6, 8)
    in_range = [x for x in range(low, high + 1) if x % b == 0]
    strict_range = [x for x in range(low + 1, high) if x % b == 0]
    even_in = [x for x in in_range if x % 2 == 0]

    noidungcauhoi = "Xét các bội của $%s$ thỏa mãn các điều kiện sau:" % (b)
    list_nb = [
        ("\\True Các bội của $%s$ nhỏ hơn $%s$ là $\\{%s\\}$" % (b, b * 4, "; ".join(str(b * i) for i in range(4))),
         "Nhân $%s$ với $0; 1; 2; 3$ được các bội nhỏ hơn $%s$ là $0; %s; %s; %s$." % (b, b * 4, b, 2 * b, 3 * b)),
        ("Tập hợp các bội của $%s$ nhỏ hơn $%s$ chỉ gồm các số khác $0$" % (b, b * 4),
         "Sai vì $0 = 0 \\cdot %s$ luôn là bội của $%s$." % (b, b))
    ]
    list_th = [
        ("\\True Có đúng $%s$ số tự nhiên $x \\in \\text{B}(%s)$ thỏa mãn $%s < x < %s$" % (len(strict_range), b, low, high),
         "Các bội của $%s$ thỏa mãn $%s < x < %s$ là $%s$, gồm $%s$ số." % (b, low, high, "; ".join(str(v) for v in strict_range), len(strict_range))),
        ("Có tất cả $%s$ số tự nhiên $x \\in \\text{B}(%s)$ thỏa mãn $%s < x < %s$" % (len(in_range), b, low, high),
         "Sai vì bất đẳng thức nghiêm ngặt $%s < x < %s$ không lấy hai đầu mút $%s$ và $%s$, nên chỉ có $%s$ số." % (low, high, low, high, len(strict_range)))
    ]
    list_vd = [
        ("\\True Số lớn nhất thuộc $\\text{B}(%s)$ và nhỏ hơn $%s$ là $%s$" % (b, high, high - b),
         "Vì $%s \\vdots %s$ nên bội lớn nhất của $%s$ nhỏ hơn hẳn $%s$ là $%s - %s = %s$." % (high, b, b, high, high, b, high - b)),
        ("Số nhỏ nhất thuộc $\\text{B}(%s)$ và lớn hơn $%s$ là $%s$" % (b, low, low),
         "Sai vì phải lớn hơn hẳn $%s$ nên số nhỏ nhất thỏa mãn là $%s + %s = %s$." % (low, low, b, low + b))
    ]
    list_vdc = [
        ("\\True Trong đoạn từ $%s$ đến $%s$, có đúng $%s$ bội chẵn của $%s$" % (low, high, len(even_in), b),
         "Các bội của $%s$ trong $[%s; %s]$ là $\\{%s\\}$, trong đó có $%s$ số chẵn là $%s$." % (b, low, high, "; ".join(str(v) for v in in_range), len(even_in), "; ".join(str(v) for v in even_in))),
        ("Mọi bội của $%s$ đều là số %s" % (b, "lẻ" if b % 2 == 0 else "chẵn"),
         "Sai vì $0$ là bội chẵn của mọi số, hoặc bội của $%s$ có thể nhận giá trị chẵn." % (b))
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
