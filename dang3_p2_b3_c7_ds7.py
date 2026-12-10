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
import qrcode
import glob
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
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
import time
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import base64
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def fmt_dec(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational):
        if val.q == 1:
            return str(val.p)
        if val.p < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.p), val.q)
        return '\\dfrac{%s}{%s}' % (val.p, val.q)
    return str(val)

def poly_to_tex(terms):
    # terms: list of (coeff, deg), sorted descending by deg
    parts = []
    for c, d in terms:
        if c == 0:
            continue
        is_neg = (c < 0)
        ac = abs(c)
        if isinstance(ac, float) and ac.is_integer():
            ac = int(ac)
        if isinstance(ac, Rational) and ac.q == 1:
            ac = int(ac.p)
        if d == 0:
            c_str = fmt_dec(ac)
        else:
            if ac == 1:
                c_str = ''
            else:
                c_str = fmt_dec(ac)
        if d == 0:
            var_str = ''
        elif d == 1:
            var_str = 'x'
        else:
            var_str = 'x^%s' % d
        term_str = c_str + var_str
        if not parts:
            parts.append(('-' if is_neg else '') + term_str)
        else:
            parts.append((' - ' if is_neg else ' + ') + term_str)
    if not parts:
        return '0'
    return ''.join(parts)

def poly_to_tex_t(terms):
    return poly_to_tex(terms).replace('x', 't')

def bt_dang3_p2_b3_c7_ds7(self):
    # Dạng 3: Đặt tính cộng, trừ theo cột dọc với đa thức khuyết bậc
    a4 = random.choice([3, 4, 5, 6])
    a1 = random.choice([-5, -4, -3, -2])
    a0 = random.choice([4, 5, 6, 7, 8])

    b4 = random.choice([-4, -3, -2, -1])
    b3 = random.choice([2, 3, 4, 5])
    b2 = random.choice([-4, -3, -2, -1])
    b1 = -a1  # Triệt tiêu bậc 1 khi cộng
    b0 = random.choice([-9, -8, -7, -6])

    F_tex = poly_to_tex([(a4, 4), (a1, 1), (a0, 0)])
    G_tex = poly_to_tex([(b4, 4), (b3, 3), (b2, 2), (b1, 1), (b0, 0)])
    Tong_tex = poly_to_tex([(a4 + b4, 4), (b3, 3), (b2, 2), (a1 + b1, 1), (a0 + b0, 0)])
    Hieu_tex = poly_to_tex([(a4 - b4, 4), (-b3, 3), (-b2, 2), (a1 - b1, 1), (a0 - b0, 0)])
    hang_tu_b2_hieu = poly_to_tex([(-b2, 2)])
    hang_tu_b2_sai = poly_to_tex([(b2, 2)])

    # Bảng tabular đặt tính minh họa
    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{r@{\\;}r@{\\;}r@{\\;}r@{\\;}r@{\\;}r}\n'
        '$F(x) =$ & $%sx^4$ & & & $%sx$ & $+ %s$ \\\\ \n'
        '$G(x) =$ & $%sx^4$ & $+ %sx^3$ & $%sx^2$ & $+ %sx$ & $%s$ \\\\ \n'
        '\\hline\n'
        '$F(x) + G(x) =$ & $%sx^4$ & $+ %sx^3$ & $%sx^2$ & & $%s$ \\\\ \n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (a4, a1, a0, b4, b3, b2, b1, b0, a4 + b4, b3, b2, a0 + b0)

    noidungcauhoi = ('''Cho hai đa thức $F(x) = %s$ và $G(x) = %s$. Khi thực hiện đặt tính theo cột dọc để tính $F(x) + G(x)$ và $F(x) - G(x)$, xét tính đúng sai của các khẳng định sau:''' % (F_tex, G_tex))

    nb_da_1_d = '\\True Khi viết $F(x)$ theo lũy thừa giảm của biến để đặt cột dọc, ta cần để trống hai vị trí ứng với bậc $3$ và bậc $2$'
    nb_da_1_s = 'Khi viết $F(x)$ theo lũy thừa giảm của biến để đặt cột dọc, ta chỉ cần để trống một vị trí ứng với bậc $3$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Hạng tử bậc nhất của đa thức $F(x) + G(x)$ bị triệt tiêu'
    th_da_1_s = 'Hạng tử bậc nhất của đa thức $F(x) + G(x)$ là $%sx$' % (2 * b1)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Hạng tử bậc $2$ của đa thức $F(x) - G(x)$ là $%s$' % hang_tu_b2_hieu
    vd_da_1_s = 'Hạng tử bậc $2$ của đa thức $F(x) - G(x)$ là $%s$' % hang_tu_b2_sai
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Đa thức $F(x) - G(x)$ sau khi thu gọn có đầy đủ tất cả các hạng tử từ bậc $4$ đến bậc $0$'
    vdc_da_1_s = 'Đa thức $F(x) - G(x)$ sau khi thu gọn bị khuyết hạng tử bậc $1$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Đa thức $F(x) = %s$ khuyết hai hạng tử bậc $3$ và bậc $2$ nên khi đặt tính theo cột dọc ta phải để trống hai vị trí ứng với bậc $3$ và bậc $2$.''' % F_tex)
    loigiai_th_1 = ('''Đặt tính cộng theo cột dọc:
%s
Cột bậc nhất có $(%sx) + (%sx) = 0$ nên hạng tử bậc nhất bị triệt tiêu.''' % (tab_tex, a1, b1))
    loigiai_vd_1 = ('''Ở cột bậc $2$, đa thức $F(x)$ khuyết bậc $2$ (hệ số bằng $0$) trừ đi $%sx^2$ của $G(x)$ ta được $0 - (%sx^2) = %s$.''' % (b2, b2, hang_tu_b2_hieu))
    loigiai_vdc_1 = ('''Ta có $F(x) - G(x) = %s$, đa thức này có đủ $5$ hạng tử với hệ số khác $0$ từ bậc $4$ đến bậc $0$.''' % Hieu_tex)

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

    shuffled_answers_nb, shuffled_solutions_nb = zip(*list(zip([nb_da_1], [loigiai_nb_1])))
    shuffled_answers_th, shuffled_solutions_th = zip(*list(zip([th_da_1], [loigiai_th_1])))
    shuffled_answers_vd, shuffled_solutions_vd = zip(*list(zip([vd_da_1], [loigiai_vd_1])))
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*list(zip([vdc_da_1], [loigiai_vdc_1])))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
