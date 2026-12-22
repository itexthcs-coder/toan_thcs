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

def bt_dang18_p2_b3_c4_hh6(self):
    b = 10 * randint(4, 6)
    a = b - 10 * randint(1, 2)
    h = randint(8, 14)
    r = randint(12, 18)
    s_hcn = b * r
    s_thang = ((a + b) * h) // 2
    s_tong = s_hcn + s_thang
    nangsuat_10 = random.choice([6, 7, 8])
    ns_str = fmt_dec(Fraction(nangsuat_10, 10))
    thoc = Fraction(s_tong * nangsuat_10, 10)
    thoc_str = fmt_dec(thoc)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(4.0,0)--(4.0,1.2)--(3.2,2.0)--(0.8,2.0)--(0,1.2)--cycle;\n'
        '\\draw[line width=1pt, dashed] (0,1.2)--(4.0,1.2) (0.8,2.0)--(0.8,1.2);\n'
        '\\node[above] at (2.0,2.0) {$%s\\text{ m}$};\n'
        '\\node[below] at (2.0,0) {$%s\\text{ m}$};\n'
        '\\node[left] at (0,0.6) {$%s\\text{ m}$};\n'
        '\\node[right] at (0.8,1.6) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (a, b, r, h)
    )

    noidungcauhoi = (
        'Một thửa ruộng có dạng gồm một phần hình chữ nhật và một phần hình thang cân với các kích thước cho như hình vẽ. '
        'Biết rằng trên mỗi mét vuông thu hoạch được $%s\\text{ kg}$ thóc. '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (ns_str, tikz)
    )

    p1 = [
        ('\\True Diện tích phần thửa ruộng hình chữ nhật bằng $%s\\text{ m}^2$' % s_hcn,
         'Đúng. Diện tích phần hình chữ nhật là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (b, r, s_hcn)),
        ('Diện tích phần thửa ruộng hình chữ nhật bằng $%s\\text{ m}^2$' % (a * r),
         'Sai. Chiều dài phần hình chữ nhật là đáy lớn $%s\\text{ m}$ nên diện tích bằng $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (b, b, r, s_hcn)),
    ]
    p2 = [
        ('\\True Diện tích phần thửa ruộng hình thang cân bằng $%s\\text{ m}^2$' % s_thang,
         'Đúng. Diện tích phần hình thang là $\\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (a, b, h, s_thang)),
        ('Diện tích phần thửa ruộng hình thang cân bằng $%s\\text{ m}^2$' % (2 * s_thang),
         'Sai. Diện tích phần hình thang là $\\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (a, b, h, s_thang)),
    ]
    p3 = [
        ('\\True Tổng diện tích của cả thửa ruộng bằng $%s\\text{ m}^2$' % s_tong,
         'Đúng. Tổng diện tích thửa ruộng là $%s + %s = %s\\text{ (m}^2\\text{)}$.' % (s_hcn, s_thang, s_tong)),
        ('Tổng diện tích của cả thửa ruộng bằng $%s\\text{ m}^2$' % (s_tong + 100),
         'Sai. Tổng diện tích bằng $%s + %s = %s\\text{ (m}^2\\text{)}$.' % (s_hcn, s_thang, s_tong)),
    ]
    p4 = [
        ('\\True Sản lượng thóc thu hoạch được trên cả thửa ruộng là $%s\\text{ kg}$' % thoc_str,
         'Đúng. Số kilôgam thóc thu được là $%s \\cdot %s = %s\\text{ (kg)}$.' % (s_tong, ns_str, thoc_str)),
        ('Sản lượng thóc thu hoạch được trên cả thửa ruộng là $%s\\text{ kg}$' % fmt_dec(thoc + 50),
         'Sai. Sản lượng thóc bằng $%s \\cdot %s = %s\\text{ (kg)}$.' % (s_tong, ns_str, thoc_str)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
