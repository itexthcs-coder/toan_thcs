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
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_tf_question(noidungcauhoi, pairs):
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        chosen = [random.choice(p) for p in pairs]
        answers = [c[0] for c in chosen]
        if 1 <= count_true_answers(answers) <= 3:
            break

    random.shuffle(chosen)
    shuffled_answers = [c[0] for c in chosen]
    shuffled_solutions = [c[1] for c in chosen]

    content = ('\\begin{minipage}{\\textwidth} \n'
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
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

def bt_dang16_p2_b3_c4_hh6(self):
    k = random.choice([3, 4, 5])
    c = randint(3, 5)
    d = k * c
    r = randint(5, d - 2)
    cv = 2 * (d + r)
    rao = cv - c
    gia = random.choice([45, 50, 60, 75])
    tien = rao * gia
    dt = d * r

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (1.3,0)--(0,0)--(0,2.2)--(3.6,2.2)--(3.6,0)--(2.3,0);\n'
        '\\draw[line width=1pt, dashed] (1.3,0)--(2.3,0);\n'
        '\\node[above] at (1.8,2.2) {$%s\\text{ m}$};\n'
        '\\node[left] at (0,1.1) {$%s\\text{ m}$};\n'
        '\\node[below] at (1.8,0) {Cổng};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (d, r)
    )

    noidungcauhoi = (
        'Một khu vườn hình chữ nhật có chiều dài $%s\\text{ m}$, chiều rộng $%s\\text{ m}$ (như hình vẽ). '
        'Người ta để một cổng vào có độ rộng bằng $\\dfrac{1}{%s}$ chiều dài, phần còn lại xung quanh làm hàng rào lưới thép. '
        'Biết giá làm mỗi mét hàng rào là $%s\\,000$ đồng. Xét tính đúng sai của các khẳng định sau:\n%s' % (d, r, k, gia, tikz)
    )

    p1 = [
        ('\\True Chu vi của khu vườn bằng $%s\\text{ m}$ và độ rộng cổng vào là $%s\\text{ m}$' % (cv, c),
         'Đúng. Chu vi khu vườn là $2 \\cdot (%s + %s) = %s\\text{ (m)}$; cổng vào rộng $\\dfrac{1}{%s} \\cdot %s = %s\\text{ (m)}$.' % (d, r, cv, k, d, c)),
        ('Độ rộng của cổng vào khu vườn là $%s\\text{ m}$' % (c + 1),
         'Sai. Cổng vào rộng $\\dfrac{1}{%s} \\cdot %s = %s\\text{ (m)}$.' % (k, d, c)),
    ]
    p2 = [
        ('\\True Độ dài hàng rào cần làm bằng $%s\\text{ m}$' % rao,
         'Đúng. Độ dài hàng rào là $%s - %s = %s\\text{ (m)}$.' % (cv, c, rao)),
        ('Độ dài hàng rào cần làm bằng $%s\\text{ m}$' % cv,
         'Sai. Cần trừ đi độ rộng cổng vào: $%s - %s = %s\\text{ (m)}$.' % (cv, c, rao)),
    ]
    p3 = [
        ('\\True Tổng chi phí làm hàng rào bằng $%s\\,000$ đồng' % fmt_int(tien),
         'Đúng. Chi phí làm hàng rào là $%s \\cdot %s\\,000 = %s\\,000$ (đồng).' % (rao, gia, fmt_int(tien))),
        ('Tổng chi phí làm hàng rào bằng $%s\\,000$ đồng' % fmt_int(cv * gia),
         'Sai. Số mét hàng rào là $%s\\text{ m}$ nên tổng tiền là $%s \\cdot %s\\,000 = %s\\,000$ (đồng).' % (rao, rao, gia, fmt_int(tien))),
    ]
    p4 = [
        ('\\True Diện tích của khu vườn bằng $%s\\text{ m}^2$' % dt,
         'Đúng. Diện tích khu vườn là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (d, r, dt)),
        ('Diện tích của khu vườn bằng $%s\\text{ m}^2$' % (dt - c * r),
         'Sai. Diện tích cả khu vườn là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (d, r, dt)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
