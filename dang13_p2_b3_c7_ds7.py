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

def bt_dang13_p2_b3_c7_ds7(self):
    # Dạng 13: Nhân đơn thức với đa thức rồi cộng/trừ
    k = random.choice([2, 3])
    p = random.choice([2, 3])
    q = random.choice([3, 4])
    c1 = random.choice([4, 5, 6])
    c2 = random.choice([2, 3])

    # A(x) = 2x(x^2 - k*x + 1) - (x^3 - q*x^2 + c1)
    a3 = 1
    a2 = -2 * k + q
    a1 = 2
    a0 = -c1

    # B(x) = x^2(x - p) + 3(x^2 - x + c2)
    b3 = 1
    b2 = -p + 3
    b1 = -3
    b0 = 3 * c2

    hs_td_tong = a0 + b0
    diff_tex = poly_to_tex([(a2 - b2, 2), (a1 - b1, 1), (a0 - b0, 0)])

    A_raw = '2x(x^2 - %sx + 1) - (x^3 - %sx^2 + %s)' % (k, q, c1)
    B_raw = 'x^2(x - %s) + 3(x^2 - x + %s)' % (p, c2)
    A_tex = poly_to_tex([(a3, 3), (a2, 2), (a1, 1), (a0, 0)])
    B_tex = poly_to_tex([(b3, 3), (b2, 2), (b1, 1), (b0, 0)])

    noidungcauhoi = ('''Cho hai đa thức $A(x) = %s$ và $B(x) = %s$. Xét tính đúng sai của các khẳng định sau:''' % (A_raw, B_raw))

    nb_da_1_d = '\\True Đa thức $A(x)$ sau khi thu gọn là $%s$' % A_tex
    nb_da_1_s = 'Đa thức $A(x)$ sau khi thu gọn là $%s$' % poly_to_tex([(a3, 3), (-2 * k - q, 2), (a1, 1), (a0, 0)])
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Đa thức $B(x)$ sau khi thu gọn là $%s$' % B_tex
    th_da_1_s = 'Đa thức $B(x)$ sau khi thu gọn là $%s$' % poly_to_tex([(b3, 3), (b2, 2), (b1, 1), (c2, 0)])
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Tổng $A(x) + B(x)$ có hệ số tự do bằng $%s$' % hs_td_tong
    vd_da_1_s = 'Tổng $A(x) + B(x)$ có hệ số tự do bằng $%s$' % (a0 - b0)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Hiệu $A(x) - B(x) = %s$ là một đa thức bậc $2$' % diff_tex
    vdc_da_1_s = 'Hiệu $A(x) - B(x)$ là một đa thức bậc $3$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Nhân đơn thức với đa thức và bỏ dấu ngoặc:\\\\* $A(x) = 2x^3 - %sx^2 + 2x - x^3 + %sx^2 - %s = %s$.''' % (2 * k, q, c1, A_tex))
    loigiai_th_1 = ('''Ta có $B(x) = x^3 - %sx^2 + 3x^2 - 3x + %s = %s$.''' % (p, 3 * c2, B_tex))
    loigiai_vd_1 = ('''Hệ số tự do của $A(x)$ là $-%s$, hệ số tự do của $B(x)$ là $%s$.\\\\* Vậy hệ số tự do của $A(x) + B(x)$ là $-%s + %s = %s$.''' % (c1, 3 * c2, c1, 3 * c2, hs_td_tong))
    loigiai_vdc_1 = ('''Ta có $A(x) - B(x) = (%s) - (%s) = %s$.\\\\* Vì hạng tử $x^3$ bị triệt tiêu và hệ số của $x^2$ là $%s \\neq 0$ nên $A(x) - B(x)$ có bậc bằng $2$.''' % (A_tex, B_tex, diff_tex, a2 - b2))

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
