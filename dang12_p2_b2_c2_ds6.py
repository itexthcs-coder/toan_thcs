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

def bt_dang12_p2_b2_c2_ds6(self):
    a = random.randint(2, 7)
    b = random.randint(1, 8)
    s = a + b
    # Guarantee unique x when y=0 and unique x when y=5! Avoid s%9 == 0 (where x=0 and x=9 both work) and (s+5)%9 == 0!
    while (s % 9) == 0 or ((s + 5) % 9) == 0:
        b = (b % 8) + 1
        s = a + b
    x_y0 = 9 - (s % 9)
    x_y5 = 9 - ((s + 5) % 9)
    num0 = a * 1000 + x_y0 * 100 + b * 10 + 0
    num5 = a * 1000 + x_y5 * 100 + b * 10 + 5

    noidungcauhoi = "Xét số tự nhiên có bốn chữ số $N = \\overline{%sx%sy}$, với $x, y$ là các chữ số." % (a, b)
    list_nb = [
        ("\\True Để $N$ chia hết cho $5$ thì $y \\in \\{0; 5\\}$",
         "Theo dấu hiệu chia hết cho $5$, chữ số tận cùng $y$ phải bằng $0$ hoặc $5$." ),
        ("Để $N$ chia hết cho cả $2$ và $5$ thì $y$ có thể bằng $5$",
         "Sai vì khi $y = 5$, $N$ không chia hết cho $2$; chỉ có $y = 0$ mới thỏa mãn." )
    ]
    list_th = [
        ("\\True Nếu $y = 0$ thì để $N$ chia hết cho $9$, chữ số $x$ duy nhất là $x = %s$" % (x_y0),
         "Khi $y = 0$, tổng chữ số là $%s + x$. Để $(%s + x) \\vdots 9$ với $0 \\le x \\le 9$ thì $x = %s$." % (s, s, x_y0)),
        ("Nếu $y = 0$ thì $x = %s$ làm $N$ chia hết cho $9$" % ((x_y0 + 3) % 10),
         "Sai vì khi $x = %s, y = 0$, tổng chữ số là $%s \\not\\vdots 9$." % ((x_y0 + 3) % 10, s + (x_y0 + 3) % 10))
    ]
    list_vd = [
        ("\\True Nếu $y = 5$ thì để $N$ chia hết cho $9$, chữ số $x$ là $x = %s$ (tạo thành số $%s$)" % (x_y5, fmt_int_space(num5)),
         "Khi $y = 5$, tổng chữ số là $%s + 5 + x = %s + x$. Để chia hết cho $9$ thì $x = %s$." % (s, s + 5, x_y5)),
        ("Khi $y = 5$, không có chữ số $x$ nào làm $N$ chia hết cho $9$",
         "Sai vì với $x = %s$ và $y = 5$, ta được số $%s$ có tổng chữ số bằng $%s \\vdots 9$." % (x_y5, fmt_int_space(num5), s + 5 + x_y5))
    ]
    list_vdc = [
        ("\\True Số $%s$ là số duy nhất có dạng $\\overline{%sx%sy}$ chia hết cho cả $2$, $5$ và $9$" % (fmt_int_space(num0), a, b),
         "Chia hết cho cả $2$ và $5$ suy ra $y = 0$; chia hết cho $9$ suy ra $x = %s$. Vậy số duy nhất là $%s$." % (x_y0, fmt_int_space(num0))),
        ("Có tất cả $4$ số dạng $\\overline{%sx%sy}$ chia hết cho cả $5$ và $9$" % (a, b),
         "Sai vì mỗi trường hợp $y = 0$ và $y = 5$ chỉ cho $1$ giá trị $x$, nên chỉ có $2$ số là $%s$ và $%s$." % (fmt_int_space(num0), fmt_int_space(num5)))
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
