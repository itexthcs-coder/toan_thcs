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

def bt_dang7_p2_b2_c2_ds6(self):
    d1 = random.randint(1, 5)
    d2 = random.randint(1, 8)
    d4 = random.randint(1, 8)
    s = d1 + d2 + d4
    while s % 9 == 0:
        d4 = (d4 % 8) + 1
        s = d1 + d2 + d4
    star9 = 9 - (s % 9)
    stars3 = [k for k in range(10) if (s + k) % 3 == 0]

    noidungcauhoi = "Cho số tự nhiên có bốn chữ số $m = \\overline{%s%s*%s}$ (với $*$ là chữ số hàng chục)." % (d1, d2, d4)
    list_nb = [
        ("\\True Tổng các chữ số của $m$ là $%s + *$" % (s),
         "Tổng các chữ số là $%s + %s + * + %s = %s + *$." % (d1, d2, d4, s)),
        ("Vì hàng đơn vị của $m$ là $%s$ nên có thể thay $*$ để thay đổi tính chia hết cho $5$ của $m$" % (d4),
         "Sai vì chữ số tận cùng $%s$ quyết định tính chia hết cho $5$, chữ số hàng chục $*$ không ảnh hưởng đến chữ số tận cùng." % (d4))
    ]
    list_th = [
        ("\\True Thay $* = %s$ thì được số $%s$ chia hết cho $9$" % (star9, fmt_int_space(d1 * 1000 + d2 * 100 + star9 * 10 + d4)),
         "Với $* = %s$, tổng chữ số bằng $%s + %s = %s \\vdots 9$." % (star9, s, star9, s + star9)),
        ("Thay $* = %s$ thì số $m$ chia hết cho $9$" % ((star9 + 3) % 10),
         "Sai vì khi $* = %s$, tổng các chữ số là $%s \\not\\vdots 9$." % ((star9 + 3) % 10, s + (star9 + 3) % 10))
    ]
    list_vd = [
        ("\\True Có $%s$ chữ số $*$ thích hợp để $m$ chia hết cho $3$, đó là $\\{%s\\}$" % (len(stars3), "; ".join(str(x) for x in stars3)),
         "Để $(%s + *) \\vdots 3$ với $0 \\le * \\le 9$, ta được $* \\in \\{%s\\}$." % (s, "; ".join(str(x) for x in stars3))),
        ("Nếu $* \\in \\{%s\\}$ thì $m$ chia hết cho $9$" % ("; ".join(str(x) for x in stars3)),
         "Sai vì trong $\\{%s\\}$ chỉ có $* = %s$ làm $m$ chia hết cho $9$." % ("; ".join(str(x) for x in stars3), star9))
    ]
    big_s3 = max(stars3)
    list_vdc = [
        ("\\True Chữ số $*$ lớn nhất để $m$ chia hết cho $3$ là $* = %s$" % (big_s3),
         "Trong tập $\\{%s\\}$, giá trị lớn nhất là $* = %s$." % ("; ".join(str(x) for x in stars3), big_s3)),
        ("Tổng tất cả các giá trị của $*$ để $m$ chia hết cho $3$ bằng $%s$" % (sum(stars3) + 5),
         "Sai vì tổng các giá trị của $*$ là $%s = %s$." % (" + ".join(str(x) for x in stars3), sum(stars3)))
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
