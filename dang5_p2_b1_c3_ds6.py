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

def bt_dang5_p2_b1_c3_ds6(self):
    u = random.randint(3, 12)
    v = random.randint(2, 10)
    w = random.randint(u + 2, u + 9)
    dist_uv = u + v
    dist_uw = w - u
    noidungcauhoi = "Trên trục số nằm ngang, xét ba điểm $A, B, C$ lần lượt biểu diễn các số nguyên $-%s$, $-%s$ và $%s$." % (w, u, v)
    list_nb = [
        ("\\True Trên trục số, thứ tự từ trái sang phải của ba điểm là $A$, rồi đến $B$, rồi đến $C$" % (),
         "Vì $-%s < -%s < %s$ nên từ trái sang phải thứ tự là $A (-%s), B (-%s), C (%s)$." % (w, u, v, w, u, v)),
        ("Điểm $A (-%s)$ nằm gần gốc $O$ hơn điểm $B (-%s)$" % (w, u),
         "Sai vì $A$ cách $O$ là $%s$ đơn vị, còn $B$ cách $O$ là $%s$ đơn vị ($%s > %s$)." % (w, u, w, u))
    ]
    list_th = [
        ("\\True Khoảng cách từ điểm $B (-%s)$ đến điểm $C (%s)$ bằng $%s$ đơn vị" % (u, v, dist_uv),
         "Từ $B (-%s)$ đến $O$ là $%s$ đơn vị và từ $O$ đến $C (%s)$ là $%s$ đơn vị, suy ra $BC = %s + %s = %s$ đơn vị." % (u, u, v, v, u, v, dist_uv)),
        ("Khoảng cách giữa hai điểm $A (-%s)$ và $B (-%s)$ bằng $%s$ đơn vị" % (w, u, w + u),
         "Sai vì $A$ và $B$ nằm cùng phía bên trái gốc $O$ nên $AB = %s - %s = %s$ đơn vị." % (w, u, dist_uw))
    ]
    list_vd = [
        ("\\True Khoảng cách từ điểm $A (-%s)$ đến điểm $C (%s)$ bằng $%s$ đơn vị" % (w, v, w + v),
         "Vì $A$ ở bên trái $O$ $%s$ đơn vị và $C$ ở bên phải $O$ $%s$ đơn vị nên $AC = %s + %s = %s$ đơn vị." % (w, v, w, v, w + v)),
        ("Trong ba điểm $A, B, C$, điểm $C (%s)$ nằm cách gốc $O$ xa nhất" % v if v < w else "Trong ba điểm $A, B, C$, điểm $B$ nằm xa gốc $O$ nhất",
         "Sai vì $A$ cách $O$ $%s$ đơn vị, $B$ cách $O$ $%s$ đơn vị, $C$ cách $O$ $%s$ đơn vị, nên điểm xa gốc $O$ nhất là $A$." % (w, u, v) if v < w else "Sai vì $A$ cách $O$ $%s$ đơn vị lớn hơn $B$ ($%s$ đơn vị)." % (w, u))
    ]
    list_vdc = [
        ("\\True Độ dài đoạn $AB$ cộng với độ dài đoạn $BC$ đúng bằng độ dài đoạn $AC = %s$ đơn vị" % (w + v),
         "Vì $B$ nằm giữa $A$ và $C$ nên $AB + BC = %s + %s = %s = AC$." % (dist_uw, dist_uv, w + v)),
        ("Có ít nhất một số nguyên nằm giữa $-%s$ và $-%s$ là số nguyên dương" % (w, u),
         "Sai vì mọi số nguyên nằm giữa hai số nguyên âm đều là số nguyên âm.")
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
