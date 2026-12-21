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

def lcm2(a, b):
    return a * b // math.gcd(a, b)

def lcm3(a, b, c):
    return lcm2(lcm2(a, b), c)

def prime_factors_dict(n):
    d = {}
    p = 2
    temp = n
    while p * p <= temp:
        while temp % p == 0:
            d[p] = d.get(p, 0) + 1
            temp //= p
        p += 1
    if temp > 1:
        d[temp] = d.get(temp, 0) + 1
    return d

def fmt_pf(d):
    parts = []
    for p in sorted(d.keys()):
        e = d[p]
        if e == 1:
            parts.append(str(p))
        else:
            parts.append("%s^{%s}" % (p, e))
    return " \\cdot ".join(parts)

def bt_dang15_p2_b5_c2_ds6(self):
    pool = [50, 108, 189, 1234, 2019, 2020]
    m1 = random.choice([12, 16, 24])
    m2 = random.choice([27, 36, 45])
    m3 = random.choice([20, 35, 50])
    m4 = random.choice([36, 45, 54])
    s1 = [x for x in pool if (x - m1) % 2 == 0]
    s2 = [x for x in pool if (x - m2) % 3 == 0]
    s3 = [x for x in pool if (x + m3) % 5 == 0]
    s4 = [x for x in pool if (x + m4) % 9 == 0]
    noidungcauhoi = "Cho tập hợp $X = \\{50; 108; 189; 1\\,234; 2\\,019; 2\\,020\\}$."
    list_nb = [
        ("\\True Có đúng $%s$ giá trị $x \\in X$ thỏa mãn $x - %s$ chia hết cho $2$" % (len(s1), m1),
         "Vì $%s \\vdots 2$ nên $(x - %s) \\vdots 2 \\Leftrightarrow x \\vdots 2$. Các số chẵn trong $X$ là $\\{%s\\}$, gồm $%s$ số." % (m1, m1, "; ".join(str(v) for v in s1), len(s1))),
        ("Mọi số $x \\in X$ làm cho $x - %s$ chia hết cho $3$ đều là số lẻ" % m2,
         "Sai vì $108 \\in X$ là số chẵn nhưng $108 - %s$ chia hết cho $3$." % m2)
    ]
    list_th = [
        ("\\True Các số $x \\in X$ để $x + %s$ chia hết cho $5$ là $\\{50; 2\\,020\\}$" % m3,
         "Vì $%s \\vdots 5$ nên $(x + %s) \\vdots 5 \\Leftrightarrow x \\vdots 5$. Chỉ có $50$ và $2\\,020$ tận cùng bằng $0$ nên chia hết cho $5$." % (m3, m3)),
        ("Tập hợp các số $x \\in X$ sao cho $x + %s$ chia hết cho $9$ có chứa số $2\\,019$" % m4,
         "Sai vì $2\\,019$ có tổng chữ số $12$ không chia hết cho $9$, còn $%s \\vdots 9$ nên $2\\,019 + %s$ không chia hết cho $9$." % (m4, m4))
    ]
    list_vd = [
        ("\\True Số phần tử $x \\in X$ đồng thời chia hết cho cả $2$ và $3$ là $1$ số duy nhất ($108$)" % (),
         "Các số chẵn là $50; 108; 1\\,234; 2\\,020$, trong đó chỉ có $108$ chia hết cho $3$, tức là $\\text{BCNN}(2, 3) = 6$." % ()),
        ("Có tất cả $3$ số thuộc $X$ thỏa mãn $(x - %s) \\vdots 9$" % m4,
         "Sai vì chỉ có $108$ và $189$ chia hết cho $9$ (gồm $2$ số)." % ())
    ]
    list_vdc = [
        ("\\True Có đúng $2$ giá trị $x \\in X$ thỏa mãn đồng thời $(x - %s) \\vdots 2$ và $(x + %s) \\vdots 5$" % (m1, m3),
         "Điều kiện này tương đương $x \\vdots \\text{BCNN}(2, 5) = 10$, tức chữ số tận cùng là $0$, gồm $50$ và $2\\,020$ ($2$ số)."),
        ("Không có phần tử nào của $X$ thuộc $\\text{BC}(2, 3, 9)$" % (),
         "Sai vì $108 \\vdots \\text{BCNN}(2, 3, 9) = 18$, nên $108 \\in \\text{BC}(2, 3, 9)$.")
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
