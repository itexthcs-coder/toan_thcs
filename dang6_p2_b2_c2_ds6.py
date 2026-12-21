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

def bt_dang6_p2_b2_c2_ds6(self):
    d1 = random.randint(2, 7)
    d2 = random.randint(1, 8)
    d3 = random.randint(1, 8)
    s = d1 + d2 + d3
    while s % 9 == 0:
        d3 = (d3 % 8) + 1
        s = d1 + d2 + d3
    star9 = 9 - (s % 9)
    stars3 = [k for k in range(10) if (s + k) % 3 == 0]

    noidungcauhoi = "Xét số có bốn chữ số $n = \\overline{%s%s%s*}$, trong đó $*$ là một chữ số." % (d1, d2, d3)
    list_nb = [
        ("\\True Để $n$ chia hết cho $2$, có $5$ cách chọn chữ số $*$ là $\\{0; 2; 4; 6; 8\\}$",
         "Số chia hết cho $2$ có chữ số tận cùng $*$ là chữ số chẵn nên $* \\in \\{0; 2; 4; 6; 8\\}$." ),
        ("Để $n$ chia hết cho $5$, chữ số $*$ có thể là $0; 2; 5$",
         "Sai vì $n \\vdots 5$ chỉ khi $* \\in \\{0; 5\\}$." )
    ]
    list_th = [
        ("\\True Để $n$ chia hết cho $9$, chữ số $*$ duy nhất thích hợp là $* = %s$" % (star9),
         "Ta có tổng các chữ số là $%s + *$. Vì $0 \\le * \\le 9$ và $(%s + *) \\vdots 9$ nên $* = %s$." % (s, s, star9)),
        ("Không có chữ số $*$ nào làm cho $n$ chia hết cho $9$",
         "Sai vì với $* = %s$ thì tổng các chữ số là $%s \\vdots 9$." % (star9, s + star9))
    ]
    list_vd = [
        ("\\True Tập hợp các chữ số $*$ để $n$ chia hết cho $3$ là $\\{%s\\}$" % ("; ".join(str(x) for x in stars3)),
         "Để $n \\vdots 3$ thì $(%s + *) \\vdots 3$, với $0 \\le * \\le 9$ ta được $* \\in \\{%s\\}$." % (s, "; ".join(str(x) for x in stars3))),
        ("Chỉ có đúng $2$ chữ số $*$ làm cho $n$ chia hết cho $3$",
         "Sai vì có tới $%s$ giá trị của $*$ là $\\{%s\\}$." % (len(stars3), "; ".join(str(x) for x in stars3)))
    ]
    div10 = (star9 == 0)
    if star9 % 2 == 0:
        list_vdc = [
            ("\\True Với $* = %s$, số $n$ chia hết cho cả $2$, $3$ và $9$" % (star9),
             "Vì $* = %s$ chẵn nên $n \\vdots 2$, đồng thời tổng chữ số bằng $%s \\vdots 9$ nên $n$ chia hết cho cả $9$ và $3$." % (star9, s + star9)),
            ("Không tồn tại chữ số $*$ nào để $n$ chia hết cho cả $2$ và $9$",
             "Sai vì $* = %s$ làm $n$ chia hết cho cả $2$ và $9$." % (star9))
        ]
    else:
        list_vdc = [
            ("\\True Không có chữ số $*$ nào để $n$ chia hết cho cả $2$ và $9$",
             "Để $n \\vdots 9$ thì buộc $* = %s$ (là chữ số lẻ), nên khi đó $n$ không chia hết cho $2$." % (star9)),
            ("Với $* = %s$, số $n$ chia hết cho cả $2$ và $9$" % (star9),
             "Sai vì $* = %s$ là chữ số lẻ nên $n \\not\\vdots 2$." % (star9))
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
