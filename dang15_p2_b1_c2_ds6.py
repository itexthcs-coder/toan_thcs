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

def bt_dang15_p2_b1_c2_ds6(self):
    m = random.choice([6, 7, 8, 9])
    q1 = random.randint(4, 12)
    r1 = random.randint(1, m - 2)
    a = m * q1 + r1
    q2 = random.randint(3, 10)
    r2 = m - r1
    b = m * q2 + r2
    r_add = m - r1

    noidungcauhoi = "Cho hai số tự nhiên $a = %s$ và $b = %s$. Xét tính chia hết khi chia cho $%s$:" % (a, b, m)
    list_nb = [
        ("\\True Số $a = %s$ chia cho $%s$ dư $%s$" % (a, m, r1),
         "Ta có $%s = %s \\cdot %s + %s$ với $0 \\le %s < %s$, nên $a$ chia $%s$ dư $%s$." % (a, q1, m, r1, r1, m, m, r1)),
        ("Số $b = %s$ chia hết cho $%s$" % (b, m),
         "Sai vì $%s = %s \\cdot %s + %s$ (dư $%s \\neq 0$)." % (b, q2, m, r2, r2))
    ]
    list_th = [
        ("\\True Số tự nhiên nhỏ nhất cần cộng thêm vào $a$ để được một bội của $%s$ là $%s$" % (m, r_add),
         "Vì $a$ chia $%s$ dư $%s$ nên cần cộng thêm $%s - %s = %s$ để $%s + %s = %s \\vdots %s$." % (m, r1, m, r1, r_add, a, r_add, a + r_add, m)),
        ("Cần trừ bớt ở $a$ đi $%s$ đơn vị để được số chia hết cho $%s$" % (r1 + 1, m),
         "Sai vì chỉ cần trừ đi số dư $%s$ để được $%s - %s = %s \\vdots %s$." % (r1, a, r1, a - r1, m))
    ]
    list_vd = [
        ("\\True Tổng $a + b$ chia hết cho $%s$" % (m),
         "Ta có $a + b = %s + %s = %s = %s \\cdot %s$, chia hết cho $%s$." % (a, b, a + b, (a + b) // m, m, m)),
        ("Tổng $a + b + 1$ chia hết cho $%s$" % (m),
         "Sai vì $(a + b) \\vdots %s$ nên $a + b + 1$ chia $%s$ dư $1$." % (m, m))
    ]
    diff_rem = abs(r1 - r2)
    if diff_rem == 0:
        st_vdc_t = ("\\True Hiệu $|a - b|$ chia hết cho $%s$" % (m), "Vì $r_1 = r_2 = %s$ nên $|%s - %s| = %s \\vdots %s$." % (r1, a, b, abs(a - b), m))
        st_vdc_f = ("Hiệu $|a - b|$ không chia hết cho $%s$" % (m), "Sai vì $|a - b| = %s \\vdots %s$." % (abs(a - b), m))
    else:
        st_vdc_t = ("\\True Hiệu $|a - b|$ không chia hết cho $%s$" % (m), "Ta có $|a - b| = %s$, chia cho $%s$ dư $%s \\neq 0$." % (abs(a - b), m, abs(a - b) % m))
        st_vdc_f = ("Hiệu $|a - b|$ chia hết cho $%s$" % (m), "Sai vì $|a - b| = %s \\not\\vdots %s$." % (abs(a - b), m))
    list_vdc = [st_vdc_t, st_vdc_f]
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
