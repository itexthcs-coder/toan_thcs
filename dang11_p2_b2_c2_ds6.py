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

def bt_dang11_p2_b2_c2_ds6(self):
    low = random.randint(105, 130)
    high = low + random.randint(35, 50)
    mult9 = [x for x in range(low, high + 1) if x % 9 == 0]
    mult23 = [x for x in range(low, high + 1) if x % 2 == 0 and x % 3 == 0]
    mult59 = [x for x in range(low, high + 1) if x % 5 == 0 and x % 9 == 0]

    noidungcauhoi = "Xét các số tự nhiên $x$ thỏa mãn $%s \\le x \\le %s$." % (low, high)
    list_nb = [
        ("\\True Có đúng $%s$ số chia hết cho $9$ trong đoạn từ $%s$ đến $%s$" % (len(mult9), low, high),
         "Các số chia hết cho $9$ trong $[%s; %s]$ là: $%s$ (gồm $%s$ số)." % (low, high, "; ".join(str(v) for v in mult9), len(mult9))),
        ("Số nhỏ nhất chia hết cho $9$ trong đoạn đã cho là $%s$" % (mult9[0] + 9),
         "Sai vì $%s < %s$ cũng thuộc $[%s; %s]$ và chia hết cho $9$." % (mult9[0], mult9[0] + 9, low, high))
    ]
    list_th = [
        ("\\True Tổng của số nhỏ nhất và số lớn nhất chia hết cho $9$ trong đoạn trên bằng $%s$" % (mult9[0] + mult9[-1]),
         "Hai số đó là $%s$ và $%s$, tổng bằng $%s + %s = %s$." % (mult9[0], mult9[-1], mult9[0], mult9[-1], mult9[0] + mult9[-1])),
        ("Mọi số chia hết cho $9$ trong đoạn trên đều là số chẵn",
         "Sai vì trong đoạn có số lẻ chia hết cho $9$ (ví dụ $%s$)." % ([v for v in mult9 if v % 2 == 1][0]))
    ]
    list_vd = [
        ("\\True Có đúng $%s$ số vừa chia hết cho $2$ vừa chia hết cho $3$ trong đoạn từ $%s$ đến $%s$" % (len(mult23), low, high),
         "Các số vừa chia hết cho $2$ vừa chia hết cho $3$ là: $%s$ (gồm $%s$ số)." % ("; ".join(str(v) for v in mult23), len(mult23))),
        ("Trong đoạn $[%s; %s]$, mọi số chia hết cho $3$ đều chia hết cho $2$" % (low, high),
         "Sai vì có các số lẻ chia hết cho $3$ (ví dụ $%s$)." % ([x for x in range(low, high + 1) if x % 3 == 0 and x % 2 == 1][0]))
    ]
    if len(mult59) > 0:
        list_vdc = [
            ("\\True Trong đoạn trên có số $%s$ chia hết cho cả $5$ và $9$" % (mult59[0]),
             "Số $%s$ tận cùng bằng $%s$ ($\\vdots 5$) và tổng chữ số chia hết cho $9$ nên chia hết cho cả $5$ và $9$." % (mult59[0], mult59[0] % 10)),
            ("Trong đoạn $[%s; %s]$ không có số nào chia hết cho cả $5$ và $9$" % (low, high),
             "Sai vì có số $%s$ chia hết cho cả $5$ và $9$." % (mult59[0]))
        ]
    else:
        list_vdc = [
            ("\\True Không có số nào trong đoạn $[%s; %s]$ chia hết cho cả $5$ và $9$" % (low, high),
             "Trong các bội của $9$ thuộc $[%s; %s]$ là $\\{%s\\}$, không có số nào tận cùng bằng $0$ hoặc $5$." % (low, high, "; ".join(str(v) for v in mult9))),
            ("Số $%s$ chia hết cho cả $5$ và $9$" % (mult9[0]),
             "Sai vì $%s$ có chữ số tận cùng là $%s$, không chia hết cho $5$." % (mult9[0], mult9[0] % 10))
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
