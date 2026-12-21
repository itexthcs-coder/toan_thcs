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

def bt_dang16_p2_b7_c1_ds6(self):
    t1 = random.randint(2, 5)
    t2 = random.randint(2, 4)
    v1 = random.randint(12, 20)
    v2 = random.randint(8, v1 - 2)
    s1 = t1 * v1
    s2 = t2 * v2
    total_s = s1 + s2
    total_t = t1 + t2

    noidungcauhoi = "Một người đi xe đạp trong $%s$ giờ. Trong $%s$ giờ đầu, người đó đi với vận tốc $%s$ km/h; trong $%s$ giờ sau, người đó đi với vận tốc $%s$ km/h." % (total_t, t1, v1, t2, v2)
    list_nb = [
        ("\\True Quãng đường người đó đi được trong $%s$ giờ đầu là $%s$ km" % (t1, s1),
         "Quãng đường đi trong $%s$ giờ đầu là $%s \\cdot %s = %s$ (km)." % (t1, t1, v1, s1)),
        ("Quãng đường người đó đi được trong $%s$ giờ sau là $%s$ km" % (t2, s2 + v2),
         "Sai vì quãng đường đi trong $%s$ giờ sau là $%s \\cdot %s = %s$ (km)." % (t2, t2, v2, s2))
    ]
    list_th = [
        ("\\True Biểu thức tính tổng quãng đường người đó đi được trong $%s$ giờ là $%s \\cdot %s + %s \\cdot %s$" % (total_t, t1, v1, t2, v2),
         "Tổng quãng đường bằng tổng quãng đường hai chặng: $%s \\cdot %s + %s \\cdot %s$." % (t1, v1, t2, v2)),
        ("Biểu thức tính tổng quãng đường đi được trong $%s$ giờ là $(%s + %s) \\cdot (%s + %s)$" % (total_t, t1, t2, v1, v2),
         "Sai vì mỗi chặng đi với thời gian và vận tốc khác nhau, không thể nhân tổng thời gian với tổng vận tốc.")
    ]
    list_vd = [
        ("\\True Tổng quãng đường người đó đi được trong $%s$ giờ là $%s$ km" % (total_t, total_s),
         "Ta có $%s \\cdot %s + %s \\cdot %s = %s + %s = %s$ (km)." % (t1, v1, t2, v2, s1, s2, total_s)),
        ("Tổng quãng đường người đó đi được trong $%s$ giờ là $%s$ km" % (total_t, total_s + 10),
         "Sai vì $%s + %s = %s$ (km)." % (s1, s2, total_s))
    ]
    list_vdc = [
        ("\\True Quãng đường đi được trong $%s$ giờ đầu nhiều hơn $%s$ giờ sau là $%s$ km" % (t1, t2, s1 - s2) if s1 > s2 else "\\True Tổng quãng đường lớn hơn $%s$ km" % (total_s - 5),
         "Ta có $s_1 = %s$ km và $s_2 = %s$ km, suy ra khẳng định đúng." % (s1, s2)),
        ("Nếu người đó đi cả $%s$ giờ với vận tốc $%s$ km/h thì tổng quãng đường không đổi" % (total_t, v1),
         "Sai vì khi đó quãng đường sẽ là $%s \\cdot %s = %s$ km $\\neq %s$ km." % (total_t, v1, total_t * v1, total_s))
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
