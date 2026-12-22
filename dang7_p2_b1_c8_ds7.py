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



def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n

def fmt_set(vals):
    return '\\{' + '; '.join(str(v) for v in vals) + '\\}'

def classify_ev(bools):
    if all(bools):
        return 'chắc chắn'
    if not any(bools):
        return 'không thể'
    return 'ngẫu nhiên'

def bt_dang7_p2_b1_c8_ds7(self):
    # Dạng 7: Phân loại biến cố khi lập phân số a/b từ hai tập hợp số tự nhiên
    mode_ab = random.choice(['lt1', 'mix'])
    if mode_ab == 'lt1':
        a_max = random.choice([3, 4])
        A = sorted(random.sample(range(1, a_max + 1), 3))
        B = sorted(random.sample(range(max(A) + 1, max(A) + 7), 3))
    else:
        A = sorted(random.sample(range(2, 10), 3))
        B = sorted(random.sample(range(2, 10), 3))

    pairs = [(a, b) for a in A for b in B]
    noidungcauhoi = ('Lập phân số $\\dfrac{a}{b}$ bằng cách chọn ngẫu nhiên tử số $a \\in %s$ và mẫu số $b \\in %s$. Xét các khẳng định sau:' % (fmt_set(A), fmt_set(B)))

    def wrong_class(cls):
        return random.choice([c for c in ['chắc chắn', 'không thể', 'ngẫu nhiên'] if c != cls])

    # a) a/b < 1
    ev1 = [a < b for a, b in pairs]
    t1 = classify_ev(ev1)
    s1 = wrong_class(t1)
    nb_da_1_d = '\\True Biến cố ``Phân số $\\dfrac{a}{b}$ nhỏ hơn $1$\'\' là biến cố %s' % t1
    nb_da_1_s = 'Biến cố ``Phân số $\\dfrac{a}{b}$ nhỏ hơn $1$\'\' là biến cố %s' % s1
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    if t1 == 'chắc chắn':
        loigiai_nb_1 = 'Vì mọi $a \\in %s$ đều nhỏ hơn mọi $b \\in %s$ ($0 < a < b$) nên phân số $\\dfrac{a}{b}$ luôn nhỏ hơn $1$. Đây là biến cố chắc chắn.' % (fmt_set(A), fmt_set(B))
    elif t1 == 'không thể':
        loigiai_nb_1 = 'Vì mọi $a \\in %s$ đều lớn hơn hoặc bằng mọi $b \\in %s$ ($a \\ge b$) nên phân số $\\dfrac{a}{b} \\ge 1$, không bao giờ nhỏ hơn $1$. Đây là biến cố không thể.' % (fmt_set(A), fmt_set(B))
    else:
        p_ok = next((a, b) for a, b in pairs if a < b)
        p_no = next((a, b) for a, b in pairs if a >= b)
        loigiai_nb_1 = 'Chẳng hạn $\\dfrac{%s}{%s} < 1$ (xảy ra) nhưng $\\dfrac{%s}{%s} \\ge 1$ (không xảy ra), do đó đây là biến cố ngẫu nhiên.' % (p_ok[0], p_ok[1], p_no[0], p_no[1])

    # b) a/b là số nguyên
    ev2 = [a % b == 0 for a, b in pairs]
    t2 = classify_ev(ev2)
    s2 = wrong_class(t2)
    th_da_1_d = '\\True Biến cố ``Phân số $\\dfrac{a}{b}$ có giá trị là số nguyên\'\' là biến cố %s' % t2
    th_da_1_s = 'Biến cố ``Phân số $\\dfrac{a}{b}$ có giá trị là số nguyên\'\' là biến cố %s' % s2
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    if t2 == 'không thể':
        loigiai_th_1 = 'Không có cặp $(a; b)$ nào với $a \\in %s, b \\in %s$ mà $a$ chia hết cho $b$, nên $\\dfrac{a}{b}$ không bao giờ là số nguyên. Đây là biến cố không thể.' % (fmt_set(A), fmt_set(B))
    elif t2 == 'chắc chắn':
        loigiai_th_1 = 'Mọi cặp $(a; b)$ đều có $a$ chia hết cho $b$ nên $\\dfrac{a}{b}$ luôn là số nguyên. Đây là biến cố chắc chắn.'
    else:
        p_ok = next((a, b) for a, b in pairs if a % b == 0)
        p_no = next((a, b) for a, b in pairs if a % b != 0)
        loigiai_th_1 = 'Chẳng hạn $\\dfrac{%s}{%s} = %s$ là số nguyên (xảy ra), nhưng $\\dfrac{%s}{%s}$ không là số nguyên (không xảy ra), nên đây là biến cố ngẫu nhiên.' % (p_ok[0], p_ok[1], p_ok[0] // p_ok[1], p_no[0], p_no[1])

    # c) mẫu b chia hết cho k_div
    k_div = random.choice([2, 3, 4, 5])
    ev3 = [b % k_div == 0 for a, b in pairs]
    t3 = classify_ev(ev3)
    s3 = wrong_class(t3)
    vd_da_1_d = '\\True Biến cố ``Mẫu số $b$ chia hết cho $%s$\'\' là biến cố %s' % (k_div, t3)
    vd_da_1_s = 'Biến cố ``Mẫu số $b$ chia hết cho $%s$\'\' là biến cố %s' % (k_div, s3)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    if t3 == 'chắc chắn':
        loigiai_vd_1 = 'Mọi phần tử $b \\in %s$ đều chia hết cho $%s$, nên đây là biến cố chắc chắn.' % (fmt_set(B), k_div)
    elif t3 == 'không thể':
        loigiai_vd_1 = 'Không có phần tử nào trong tập $B = %s$ chia hết cho $%s$, nên đây là biến cố không thể.' % (fmt_set(B), k_div)
    else:
        b_ok = next(b for b in B if b % k_div == 0)
        b_no = next(b for b in B if b % k_div != 0)
        loigiai_vd_1 = 'Nếu chọn $b = %s$ thì biến cố xảy ra, nhưng nếu chọn $b = %s$ thì biến cố không xảy ra, nên đây là biến cố ngẫu nhiên.' % (b_ok, b_no)

    # d) phân số tối giản
    ev4 = [math.gcd(a, b) == 1 for a, b in pairs]
    t4 = classify_ev(ev4)
    s4 = wrong_class(t4)
    vdc_da_1_d = '\\True Biến cố ``Phân số $\\dfrac{a}{b}$ tối giản\'\' là biến cố %s' % t4
    vdc_da_1_s = 'Biến cố ``Phân số $\\dfrac{a}{b}$ tối giản\'\' là biến cố %s' % s4
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    if t4 == 'chắc chắn':
        loigiai_vdc_1 = 'Với mọi $a \\in %s$ và $b \\in %s$, ta luôn có $\\gcd(a, b) = 1$, nên phân số $\\dfrac{a}{b}$ luôn tối giản. Đây là biến cố chắc chắn.' % (fmt_set(A), fmt_set(B))
    elif t4 == 'không thể':
        loigiai_vdc_1 = 'Với mọi cặp $(a; b)$ đều có $\\gcd(a, b) > 1$, nên phân số $\\dfrac{a}{b}$ không bao giờ tối giản. Đây là biến cố không thể.'
    else:
        p_ok = next((a, b) for a, b in pairs if math.gcd(a, b) == 1)
        p_no = next((a, b) for a, b in pairs if math.gcd(a, b) > 1)
        loigiai_vdc_1 = 'Chẳng hạn phân số $\\dfrac{%s}{%s}$ là phân số tối giản (xảy ra), nhưng phân số $\\dfrac{%s}{%s}$ chưa tối giản (không xảy ra), do đó đây là biến cố ngẫu nhiên.' % (p_ok[0], p_ok[1], p_no[0], p_no[1])

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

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
