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

def bt_dang20_p2_b3_c4_hh6(self):
    # Chọn các bộ sao cho diện tích bãi cỏ chia hết cho m (diện tích 1 túi gieo được)
    a = randint(24, 34)
    b = a + 2 * randint(5, 8)
    h = randint(20, 26)
    if ((a + b) * h) % 2 != 0:
        h += 1
    s_thang = ((a + b) * h) // 2
    d_nha = randint(12, 18)
    r_nha = None
    m = None
    cands_r = list(range(8, h - 3))
    random.shuffle(cands_r)
    for rc in cands_r:
        sc = s_thang - d_nha * rc
        u_list = [u for u in range(25, 45) if sc % u == 0]
        if u_list:
            r_nha = rc
            m = random.choice(u_list)
            break
    if r_nha is None:
        r_nha = randint(10, h - 4)
        while True:
            sc = s_thang - d_nha * r_nha
            u_list = [u for u in range(25, 45) if sc % u == 0]
            if u_list:
                m = random.choice(u_list)
                break
            d_nha += 1
    s_nha = d_nha * r_nha
    s_co = s_thang - s_nha
    so_tui = s_co // m

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(5.4,0)--(4.3,2.4)--(1.1,2.4)--cycle;\n'
        '\\draw[line width=1pt] (2.5,0.3) rectangle (3.9,1.9);\n'
        '\\draw[line width=1pt, dashed] (1.3,2.4)--(1.3,0);\n'
        '\\node[above] at (2.7,2.4) {$%s\\text{ m}$};\n'
        '\\node[below] at (2.7,0) {$%s\\text{ m}$};\n'
        '\\node[right] at (1.3,1.2) {$%s\\text{ m}$};\n'
        '\\node at (3.2,1.1) {Nhà};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (a, b, h)
    )

    noidungcauhoi = (
        'Một khu đất hình thang có hai đáy dài $%s\\text{ m}$ và $%s\\text{ m}$, chiều cao $%s\\text{ m}$. '
        'Bên trong người ta xây một ngôi nhà trên phần đất hình chữ nhật kích thước $%s\\text{ m} \\times %s\\text{ m}$, '
        'phần đất còn lại trồng cỏ làm sân vườn (như hình vẽ). Biết một túi hạt giống cỏ gieo vừa đủ trên $%s\\text{ m}^2$ đất. '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (a, b, h, d_nha, r_nha, m, tikz)
    )

    p1 = [
        ('\\True Diện tích của toàn bộ khu đất hình thang bằng $%s\\text{ m}^2$' % s_thang,
         'Đúng. Diện tích khu đất hình thang là $\\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (a, b, h, s_thang)),
        ('Diện tích của toàn bộ khu đất hình thang bằng $%s\\text{ m}^2$' % ((a + b) * h),
         'Sai. Diện tích hình thang là $\\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (a, b, h, s_thang)),
    ]
    p2 = [
        ('\\True Diện tích khu đất xây nhà bằng $%s\\text{ m}^2$' % s_nha,
         'Đúng. Diện tích khu đất xây nhà là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (d_nha, r_nha, s_nha)),
        ('Diện tích khu đất xây nhà bằng $%s\\text{ m}^2$' % (2 * (d_nha + r_nha)),
         'Sai. $%s\\text{ m}$ là chu vi khu đất làm nhà; diện tích là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (2 * (d_nha + r_nha), d_nha, r_nha, s_nha)),
    ]
    p3 = [
        ('\\True Diện tích phần đất trồng cỏ bằng $%s\\text{ m}^2$' % s_co,
         'Đúng. Diện tích bãi cỏ là $%s - %s = %s\\text{ (m}^2\\text{)}$.' % (s_thang, s_nha, s_co)),
        ('Diện tích phần đất trồng cỏ bằng $%s\\text{ m}^2$' % (s_co - 20),
         'Sai. Diện tích phần trồng cỏ là $%s - %s = %s\\text{ (m}^2\\text{)}$.' % (s_thang, s_nha, s_co)),
    ]
    p4 = [
        ('\\True Để gieo hết phần đất trồng cỏ cần dùng đúng $%s$ túi hạt giống' % so_tui,
         'Đúng. Số túi hạt giống cần dùng là $%s : %s = %s$ (túi).' % (s_co, m, so_tui)),
        ('Để gieo hết phần đất trồng cỏ cần dùng ít nhất $%s$ túi hạt giống' % (so_tui + 2),
         'Sai. Vì $%s : %s = %s$ nên chỉ cần đúng $%s$ túi hạt giống.' % (s_co, m, so_tui, so_tui)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
