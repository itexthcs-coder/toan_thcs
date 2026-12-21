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

def bt_dang11_p2_b7_c1_ds6(self):
    x1 = random.randint(6, 18)
    b1 = random.randint(2, x1 - 2)
    a1 = random.randint(2, 6)
    c1 = random.randint(2, 5)
    rhs1 = a1 * (x1 - b1) + (c1 ** 2)

    x2 = random.randint(4, 15)
    p2 = random.randint(2, 7)
    n2 = random.randint(2, 5)
    m2 = random.randint(3, 12)
    rhs2 = m2 + n2 * (x2 + p2)

    noidungcauhoi = "Tìm số tự nhiên $x$ thỏa mãn các đẳng thức: (1) $%s \\cdot (x - %s) + %s^2 = %s$ và (2) $%s + %s \\cdot (x + %s) = %s$." % (a1, b1, c1, rhs1, m2, n2, p2, rhs2)
    list_nb = [
        ("\\True Trong đẳng thức (1), ta tìm được $%s \\cdot (x - %s) = %s$" % (a1, b1, rhs1 - c1 ** 2),
         "Ta có $%s^2 = %s$, suy ra $%s \\cdot (x - %s) = %s - %s = %s$." % (c1, c1 ** 2, a1, b1, rhs1, c1 ** 2, rhs1 - c1 ** 2)),
        ("Trong đẳng thức (1), bước đầu tiên có thể cộng $%s + %s^2$ rồi nhân với $(x - %s)$" % (a1, c1, b1),
         "Sai vì $%s$ đang nhân với $(x - %s)$, không được cộng trước với $%s^2$." % (a1, b1, c1))
    ]
    list_th = [
        ("\\True Số tự nhiên $x$ thỏa mãn đẳng thức (1) là $x = %s$" % (x1),
         "Từ $%s \\cdot (x - %s) = %s \\Rightarrow x - %s = %s \\Rightarrow x = %s$." % (a1, b1, rhs1 - c1 ** 2, b1, x1 - b1, x1)),
        ("Số tự nhiên $x$ thỏa mãn đẳng thức (1) là $x = %s$" % (x1 + b1),
         "Sai vì giải đúng ta được $x = %s$." % (x1))
    ]
    list_vd = [
        ("\\True Số tự nhiên $x$ thỏa mãn đẳng thức (2) là $x = %s$" % (x2),
         "Ta có $%s \\cdot (x + %s) = %s - %s = %s \\Rightarrow x + %s = %s \\Rightarrow x = %s$." % (n2, p2, rhs2, m2, rhs2 - m2, p2, x2 + p2, x2)),
        ("Số tự nhiên $x$ thỏa mãn đẳng thức (2) là $x = %s$" % (x2 + p2),
         "Sai vì $x + %s = %s \\Rightarrow x = %s$, không phải $%s$." % (p2, x2 + p2, x2, x2 + p2))
    ]
    list_vdc = [
        ("\\True Tổng hai giá trị $x$ tìm được từ (1) và (2) bằng $%s$" % (x1 + x2),
         "Tổng hai giá trị $x$ tìm được là $%s + %s = %s$." % (x1, x2, x1 + x2)),
        ("Có giá trị chung của $x$ cùng thỏa mãn cả hai đẳng thức (1) và (2)" if x1 != x2 else "Không có số tự nhiên $x$ nào thỏa mãn (1)",
         "Với (1) ta có $x = %s$ và với (2) ta có $x = %s$ nên khẳng định sai." % (x1, x2))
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
