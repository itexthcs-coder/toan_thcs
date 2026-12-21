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

def bt_dang10_p2_b1_c2_ds6(self):
    m = random.choice([5, 6, 7, 8])
    a = m * random.randint(4, 10)
    b = m * random.randint(2, 6) + random.randint(1, m - 1)
    x_good1 = m * random.randint(2, 5)
    x_good2 = m * random.randint(6, 9)
    x_bad1 = m * random.randint(2, 5) + random.randint(1, m - 1)
    x_bad2 = m * random.randint(6, 9) + random.randint(1, m - 1)
    pool = sorted([x_good1, x_good2, x_bad1, x_bad2])
    set_str = "; ".join(str(v) for v in pool)
    while a <= max(pool):
        a += m * 3

    noidungcauhoi = "Cho tập hợp $X = \\{%s\\}$ và các biểu thức $A(x) = %s + x$, $B(x) = %s - x$." % (set_str, a, a)
    list_nb = [
        ("\\True Với $x = %s$, tổng $A(x) = %s + %s$ chia hết cho $%s$" % (x_good1, a, x_good1, m),
         "Vì $%s \\vdots %s$ và $%s \\vdots %s$ nên $(%s + %s) \\vdots %s$." % (a, m, x_good1, m, a, x_good1, m)),
        ("Với $x = %s$, tổng $A(x) = %s + %s$ chia hết cho $%s$" % (x_bad1, a, x_bad1, m),
         "Sai vì $%s \\vdots %s$ nhưng $%s \\not\\vdots %s$ nên $(%s + %s) \\not\\vdots %s$." % (a, m, x_bad1, m, a, x_bad1, m))
    ]
    list_th = [
        ("\\True Có đúng $2$ giá trị của $x \\in X$ làm cho $%s + x$ chia hết cho $%s$" % (a, m),
         "Vì $%s \\vdots %s$ nên cần $x \\vdots %s$. Trong $X$, có $2$ số chia hết cho $%s$ là $%s$ và $%s$." % (a, m, m, m, x_good1, x_good2)),
        ("Chỉ có duy nhất $1$ giá trị của $x \\in X$ làm cho $%s + x$ chia hết cho $%s$" % (a, m),
         "Sai vì có tới $2$ giá trị thỏa mãn là $%s$ và $%s$." % (x_good1, x_good2))
    ]
    list_vd = [
        ("\\True Với $x \\in \\{%s; %s\\}$ thì hiệu $B(x) = %s - x$ không chia hết cho $%s$" % (x_bad1, x_bad2, a, m),
         "Vì $%s \\vdots %s$ còn $%s \\not\\vdots %s$ và $%s \\not\\vdots %s$ nên $B(x) \\not\\vdots %s$." % (a, m, x_bad1, m, x_bad2, m, m)),
        ("Với $x = %s$, hiệu $%s - x$ không chia hết cho $%s$" % (x_good2, a, m),
         "Sai vì cả $%s$ và $%s$ đều chia hết cho $%s$ nên $(%s - %s) \\vdots %s$." % (a, x_good2, m, a, x_good2, m))
    ]
    b_fix = m - (b % m)
    list_vdc = [
        ("\\True Để biểu thức $%s + x$ chia hết cho $%s$ thì $x$ cần chia cho $%s$ dư $%s$" % (b, m, m, b_fix),
         "Vì $%s$ chia $%s$ dư $%s$, nên cộng thêm $x$ chia $%s$ dư $%s$ sẽ cho tổng có số dư $%s + %s = %s \\vdots %s$." % (b, m, b % m, m, b_fix, b % m, b_fix, m, m)),
        ("Không tồn tại số tự nhiên $x$ nào để $%s + x$ chia hết cho $%s$" % (b, m),
         "Sai vì chỉ cần chọn $x = %s$ (hoặc $x = %s + k \\cdot %s$) thì $(%s + x) \\vdots %s$." % (b_fix, b_fix, m, b, m))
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
