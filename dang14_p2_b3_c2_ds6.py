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

def bt_dang14_p2_b3_c2_ds6(self):
    # Style BT 2.27: x <= 22 such that (100 - x) div 4, and (18 + 90 + x) div 9
    def is_p(v):
        return v >= 2 and all(v % d != 0 for d in range(2, int(v ** 0.5) + 1))
    m_limit = random.choice([20, 22, 24])
    x_a = [x for x in range(m_limit + 1) if (100 - x) % 4 == 0]
    x_b = [x for x in range(m_limit + 1) if (108 + x) % 9 == 0]
    common_x = [x for x in x_a if x in x_b]

    noidungcauhoi = "Xét các số tự nhiên $x$ không vượt quá $%s$ ($x \\le %s$)." % (m_limit, m_limit)
    list_nb = [
        ("\\True Điều kiện $100 - x$ chia hết cho $4$ tương đương với $x$ chia hết cho $4$",
         "Vì $100 = 4 \\cdot 25 \\vdots 4$ nên hiệu $(100 - x) \\vdots 4$ khi và chỉ khi $x \\vdots 4$."),
        ("Để $18 + 90 + x$ chia hết cho $9$, số $x$ có thể bằng $3$",
         "Sai vì $18 \\vdots 9$ và $90 \\vdots 9$, nên cần $x \\vdots 9$; mà $3 \\not\\vdots 9$.")
    ]
    list_th = [
        ("\\True Tập hợp các số tự nhiên $x \\le %s$ sao cho $(100 - x) \\vdots 4$ là $\\{%s\\}$" % (m_limit, "; ".join(str(v) for v in x_a)),
         "Các bội của $4$ không vượt quá $%s$ là $\\{%s\\}$." % (m_limit, "; ".join(str(v) for v in x_a))),
        ("Chỉ có $5$ số tự nhiên $x \\le %s$ để $(100 - x) \\vdots 4$" % (m_limit),
         "Sai vì kể cả $x = 0$, ta có tới $%s$ giá trị là $\\{%s\\}$." % (len(x_a), "; ".join(str(v) for v in x_a)))
    ]
    list_vd = [
        ("\\True Tập hợp các số tự nhiên $x \\le %s$ sao cho $(18 + 90 + x) \\vdots 9$ là $\\{%s\\}$" % (m_limit, "; ".join(str(v) for v in x_b)),
         "Các bội của $9$ không vượt quá $%s$ là $\\{%s\\}$." % (m_limit, "; ".join(str(v) for v in x_b))),
        ("Trong các giá trị $x$ để $(18 + 90 + x) \\vdots 9$, có đúng $1$ số nguyên tố",
         "Sai vì các số tìm được là $%s$ đều không phải số nguyên tố ($0$ không là số nguyên tố, còn $9; 18$ đều là hợp số)." % ("; ".join(str(v) for v in x_b)))
    ]
    list_vdc = [
        ("\\True Giá trị duy nhất $x \\le %s$ để vừa có $(100 - x) \\vdots 4$ vừa có $(18 + 90 + x) \\vdots 9$ là $x = 0$" % (m_limit),
         "Phần tử chung duy nhất của $\\{%s\\}$ và $\\{%s\\}$ là $x = 0$." % ("; ".join(str(v) for v in x_a), "; ".join(str(v) for v in x_b))),
        ("Số lớn nhất thỏa mãn $(100 - x) \\vdots 4$ với $x \\le %s$ là một số nguyên tố" % (m_limit),
         "Sai vì số lớn nhất đó là $%s$, là một hợp số." % (x_a[-1]))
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
