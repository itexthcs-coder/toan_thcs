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
    sign = "-" if n < 0 else ""
    s = str(abs(n))
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return sign + '\\,'.join(reversed(res))

def bt_dang12_p2_b2_c3_ds6(self):
    d1 = random.choice([5, 6, 7])
    star1 = random.randint(2, 8)
    n1 = d1 * 10 + star1
    n2 = 100 - n1
    n3 = random.randint(715, 845)
    star23_tens = random.choice([2, 3])
    s_u = random.randint(2, 8)
    s_d = random.randint(1, 7)
    add3 = star23_tens * 100 + s_d * 10 + s_u
    res2 = -n3 + add3
    noidungcauhoi = "Tìm các chữ số thích hợp thay cho các dấu $*$ trong hai phép tính sau: $(-\\overline{%s*}) + (-%s) = -100$ (1) và $(-%s) + \\overline{%s**} = %s$ (2)." % (d1, n2, n3, star23_tens, res2)
    list_nb = [
        ("\\True Ở phép tính (1), ta có $\\overline{%s*} + %s = 100$" % (d1, n2),
         "Vì $(-\\overline{%s*}) + (-%s) = -(\\overline{%s*} + %s) = -100$ nên $\\overline{%s*} + %s = 100$." % (d1, n2, d1, n2, d1, n2)),
        ("Chữ số $*$ trong phép tính (1) bằng $%s$" % (star1 + 1 if star1 < 9 else star1 - 1),
         "Sai vì $100 - %s = %s$ nên $* = %s$." % (n2, n1, star1))
    ]
    list_th = [
        ("\\True Trong phép tính (1), giá trị của dấu $*$ là $%s$" % star1,
         "Ta có $\\overline{%s*} = 100 - %s = %s$, suy ra $* = %s$." % (d1, n2, n1, star1)),
        ("Ở phép tính (2), vì kết quả là số âm nên $\\overline{%s**} > %s$" % (star23_tens, n3),
         "Sai vì tổng khác dấu là số âm khi và chỉ khi phần số tự nhiên của số âm lớn hơn, tức là $\\overline{%s**} < %s$." % (star23_tens, n3))
    ]
    list_vd = [
        ("\\True Ở phép tính (2), giá trị của số có ba chữ số $\\overline{%s**}$ bằng $%s$" % (star23_tens, add3),
         "Từ $(-%s) + \\overline{%s**} = %s \\Rightarrow \\overline{%s**} = %s - %s = %s$." % (n3, star23_tens, res2, star23_tens, n3, -res2, add3)),
        ("Ở phép tính (2), chữ số hàng đơn vị trong $\\overline{%s**}$ bằng $%s$" % (star23_tens, s_d),
         "Sai vì $\\overline{%s**} = %s$ có chữ số hàng chục là $%s$ và chữ số hàng đơn vị là $%s$." % (star23_tens, add3, s_d, s_u))
    ]
    list_vdc = [
        ("\\True Tổng tất cả các chữ số thay vào ba dấu $*$ ở hai phép tính (1) và (2) bằng $%s$" % (star1 + s_d + s_u),
         "Ba chữ số lần lượt là $%s, %s, %s$, tổng là $%s + %s + %s = %s$." % (star1, s_d, s_u, star1, s_d, s_u, star1 + s_d + s_u)),
        ("Trong phép tính (2), hai chữ số ở vị trí $**$ luôn bằng nhau" % (),
         "Sai: hai chữ số hàng chục và hàng đơn vị là $%s$ và $%s$." % (s_d, s_u))
    ]
    if s_d == s_u:
        list_vdc[1] = (
            "Số $\\overline{%s**}$ trong phép tính (2) lớn hơn $500$" % star23_tens,
            "Sai vì $\\overline{%s**} = %s < 500$." % (star23_tens, add3)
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
