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

def bt_dang9_p2_b7_c1_ds6(self):
    base = random.randint(2, 7)
    m = random.randint(5, 9)
    n = random.randint(2, 4)
    p = random.randint(2, 5)
    expE = m + n - p
    expF = m - n + p
    exprE = "%s^%s \\cdot %s^%s : %s^%s" % (base, m, base, n, base, p)
    exprF = "%s^%s : %s^%s \\cdot %s^%s" % (base, m, base, n, base, p)

    noidungcauhoi = "Cho hai biểu thức $E = %s$ và $F = %s$." % (exprE, exprF)
    list_nb = [
        ("\\True Viết dưới dạng một lũy thừa, $E = %s^{%s}$" % (base, expE),
         "Thực hiện từ trái sang phải: $E = %s^{%s + %s} : %s^%s = %s^{%s - %s} = %s^{%s}$." % (base, m, n, base, p, base, m + n, p, base, expE)),
        ("Viết dưới dạng một lũy thừa, $E = %s^{%s}$" % (base, m * n - p),
         "Sai vì khi nhân hai lũy thừa cùng cơ số ta cộng hai số mũ chứ không nhân, nên $E = %s^{%s}$." % (base, expE))
    ]
    list_th = [
        ("\\True Viết dưới dạng một lũy thừa, $F = %s^{%s}$" % (base, expF),
         "Thực hiện chia rồi nhân từ trái sang phải: $F = %s^{%s - %s} \\cdot %s^%s = %s^{%s + %s} = %s^{%s}$." % (base, m, n, base, p, base, m - n, p, base, expF)),
        ("Viết dưới dạng một lũy thừa, $F = %s^{%s}$" % (base, m - n - p if m > n + p else expF + 3),
         "Sai vì không được cộng số mũ $%s + %s$ sau dấu chia trước khi chia. Kết quả đúng là $F = %s^{%s}$." % (n, p, base, expF))
    ]
    same = (expE == expF)
    if same:
        st_vd = ("\\True Hai biểu thức $E$ và $F$ có giá trị bằng nhau", "Vì $E = %s^{%s}$ và $F = %s^{%s}$ có cùng cơ số và số mũ nên $E = F$." % (base, expE, base, expF))
        st_vd_f = ("Giá trị của $E$ lớn hơn giá trị của $F$", "Sai vì $E = F = %s^{%s}$." % (base, expE))
    else:
        big = "E" if expE > expF else "F"
        small = "F" if expE > expF else "E"
        st_vd = ("\\True Giá trị của $%s$ lớn hơn giá trị của $%s$" % (big, small), "Vì $%s^{%s} > %s^{%s}$ nên $%s > %s$." % (base, max(expE, expF), base, min(expE, expF), big, small))
        st_vd_f = ("Hai biểu thức $E$ và $F$ có giá trị bằng nhau", "Sai vì $E = %s^{%s}$ còn $F = %s^{%s}$." % (base, expE, base, expF))
    list_vd = [st_vd, st_vd_f]

    exp_sum = expE + expF
    list_vdc = [
        ("\\True Tích $E \\cdot F$ viết dưới dạng một lũy thừa là $%s^{%s}$" % (base, exp_sum),
         "Ta có $E \\cdot F = %s^{%s} \\cdot %s^{%s} = %s^{%s + %s} = %s^{%s}$." % (base, expE, base, expF, base, expE, expF, base, exp_sum)),
        ("Tích $E \\cdot F$ viết dưới dạng một lũy thừa là $%s^{%s}$" % (base, expE * expF),
         "Sai vì khi nhân hai lũy thừa cùng cơ số ta cộng hai số mũ: $%s^{%s + %s} = %s^{%s}$." % (base, expE, expF, base, exp_sum))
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
