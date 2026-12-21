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

def bt_dang13_p2_b7_c1_ds6(self):
    a = random.randint(2, 6)
    b = random.randint(3, 8)
    c = random.randint(2, 5)
    d = random.randint(1, 5)
    v_none = a + b * c + d
    v_left = (a + b) * c + d
    v_right = a + b * (c + d)
    v_both = (a + b) * (c + d)
    while len({v_none, v_left, v_right, v_both}) < 4:
        a += 1
        v_none = a + b * c + d
        v_left = (a + b) * c + d
        v_right = a + b * (c + d)
        v_both = (a + b) * (c + d)

    noidungcauhoi = "Xét biểu thức $%s + %s \\cdot %s + %s$ và các cách đặt thêm dấu ngoặc tròn vào biểu thức đó." % (a, b, c, d)
    list_nb = [
        ("\\True Khi không đặt thêm dấu ngoặc, biểu thức có giá trị bằng $%s$" % (v_none),
         "Thực hiện nhân trước cộng sau: $%s + %s \\cdot %s + %s = %s + %s + %s = %s$." % (a, b, c, d, a, b * c, d, v_none)),
        ("Khi không đặt thêm dấu ngoặc, biểu thức có giá trị bằng $%s$" % (v_left),
         "Sai vì khi không có ngoặc ta phải tính $%s \\cdot %s$ trước, cho kết quả $%s$." % (b, c, v_none))
    ]
    list_th = [
        ("\\True Đặt ngoặc thành $(%s + %s) \\cdot %s + %s$ cho giá trị bằng $%s$" % (a, b, c, d, v_left),
         "Ta có $(%s + %s) \\cdot %s + %s = %s \\cdot %s + %s = %s$." % (a, b, c, d, a + b, c, d, v_left)),
        ("Đặt ngoặc thành $%s + %s \\cdot (%s + %s)$ cho giá trị bằng $%s$" % (a, b, c, d, v_none),
         "Sai vì $%s + %s \\cdot (%s + %s) = %s + %s \\cdot %s = %s \\neq %s$." % (a, b, c, d, a, b, c + d, v_right, v_none))
    ]
    list_vd = [
        ("\\True Biểu thức $(%s + %s) \\cdot (%s + %s)$ có giá trị lớn nhất trong cả bốn trường hợp" % (a, b, c, d),
         "Ta có $v_{none}=%s$, $v_{1}=%s$, $v_{2}=%s$, $v_{max}=(%s+%s)\\cdot(%s+%s)=%s$ là lớn nhất." % (v_none, v_left, v_right, a, b, c, d, v_both)),
        ("Không thể đặt dấu ngoặc để biểu thức đạt giá trị lớn hơn $%s$" % (max(v_left, v_right)),
         "Sai vì biểu thức $(%s + %s) \\cdot (%s + %s) = %s > %s$." % (a, b, c, d, v_both, max(v_left, v_right)))
    ]
    list_vdc = [
        ("\\True Để biểu thức có giá trị bằng $%s$, ta phải đặt dấu ngoặc là $%s + %s \\cdot (%s + %s)$" % (v_right, a, b, c, d),
         "Tính trực tiếp: $%s + %s \\cdot (%s + %s) = %s + %s = %s$." % (a, b, c, d, a, b * (c + d), v_right)),
        ("Giá trị nhỏ nhất có thể thu được khi đặt hoặc không đặt ngoặc là $%s$" % (v_left),
         "Sai vì giá trị nhỏ nhất là khi không đặt ngoặc: $%s < %s$." % (v_none, v_left))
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
