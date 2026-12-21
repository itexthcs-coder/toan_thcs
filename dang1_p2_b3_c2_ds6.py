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

def bt_dang1_p2_b3_c2_ds6(self):
    p = random.choice([3, 5, 7, 11])
    c = random.choice([6, 8, 9, 10])
    divs_c = [d for d in range(1, c + 1) if c % d == 0]

    noidungcauhoi = "Xét phân loại theo số lượng ước của các số tự nhiên: $0$; $1$; $%s$; $%s$." % (p, c)
    list_nb = [
        ("\\True Số $%s$ là số nguyên tố vì nó lớn hơn $1$ và chỉ có đúng $2$ ước là $1$ và $%s$" % (p, p),
         "Số $%s > 1$ và $\\text{Ư}(%s) = \\{1; %s\\}$ có đúng $2$ ước nên $%s$ là số nguyên tố." % (p, p, p, p)),
        ("Số $1$ là số nguyên tố nhỏ nhất",
         "Sai vì số $1$ chỉ có duy nhất $1$ ước là chính nó; số nguyên tố phải lớn hơn $1$ và có đúng $2$ ước.")
    ]
    list_th = [
        ("\\True Số $%s$ là hợp số vì nó có $%s$ ước (nhiều hơn $2$ ước)" % (c, len(divs_c)),
         "Ta có $\\text{Ư}(%s) = \\{%s\\}$ gồm $%s$ ước nên $%s$ là hợp số." % (c, "; ".join(str(x) for x in divs_c), len(divs_c), c)),
        ("Số $0$ là hợp số vì có nhiều hơn hai ước",
         "Sai vì $0$ và $1$ không phải là số nguyên tố và cũng không phải là hợp số.")
    ]
    list_vd = [
        ("\\True Cả số $0$ và số $1$ đều không là số nguyên tố và không là hợp số",
         "Theo quy ước bài học, hai số $0$ và $1$ không thuộc nhóm số nguyên tố và cũng không thuộc nhóm hợp số."),
        ("Số $0$ không chia hết cho $%s$ và không chia hết cho $%s$" % (p, c),
         "Sai vì $0$ chia hết cho mọi số tự nhiên khác $0$ ($0 \\vdots %s$ và $0 \\vdots %s$)." % (p, c))
    ]
    list_vdc = [
        ("\\True Tổng $%s + %s$ bằng $%s$" % (p, c, p + c),
         "Ta có $%s + %s = %s$." % (p, c, p + c)) if (p + c) % 2 == 0 and (p + c) > 2 else (
             "\\True Tích $%s \\cdot %s$ là một hợp số" % (p, c),
             "Tích $%s \\cdot %s = %s$ có các ước $1; %s; %s; %s$ (nhiều hơn $2$ ước) nên là hợp số." % (p, c, p * c, p, c, p * c)
         ),
        ("Tích $%s \\cdot %s$ là một số nguyên tố" % (p, c),
         "Sai vì tích $%s \\cdot %s = %s$ chia hết cho cả $%s$ và $%s$ nên là hợp số." % (p, c, p * c, p, c))
    ]
    # Make list_vdc true statement sharper!
    list_vdc[0] = (
        "\\True Tích $%s \\cdot %s$ là một hợp số" % (p, c),
        "Tích $%s \\cdot %s = %s$ ngoài $1$ và chính nó còn có ước là $%s$ và $%s$ nên chắc chắn là hợp số." % (p, c, p * c, p, c)
    )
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
