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

def bt_dang7_p2_b3_c7_ds7(self):
    # Dạng 7: Tính chất giao hoán và kết hợp của phép cộng đa thức
    k1 = random.choice([5, 6, 7, 8])
    k2 = random.choice([-4, -3, -2])
    k3 = random.choice([2, 3, 4])
    c1 = random.choice([-9, -8, -7])
    d1 = random.randint(2, 5)
    c3 = c1 + d1  # P1 + P3 = d1

    m1 = random.choice([3, 4, 5])
    m2 = random.choice([-6, -5, -4])
    c2 = random.choice([4, 5, 6])
    d2 = random.randint(1, 4)
    c4 = d2 - c2  # P2 + P4 = d2

    P1_tex = poly_to_tex([(k1, 5), (k2, 3), (k3, 1), (c1, 0)])
    P2_tex = poly_to_tex([(-m1, 5), (-m2, 2), (-k3, 1), (c2, 0)])
    P3_tex = poly_to_tex([(-k1, 5), (-k2, 3), (-k3, 1), (c3, 0)])
    P4_tex = poly_to_tex([(m1, 5), (m2, 2), (k3, 1), (c4, 0)])

    tong_4 = d1 + d2
    hieu_4 = d1 - d2

    noidungcauhoi = ('''Cho bốn đa thức: $P_1(x) = %s$; $P_2(x) = %s$; $P_3(x) = %s$; $P_4(x) = %s$. Xét tính đúng sai của các khẳng định sau:''' % (P1_tex, P2_tex, P3_tex, P4_tex))

    nb_da_1_d = '\\True $P_1(x) + P_3(x) = %s$' % d1
    nb_da_1_s = '$P_1(x) + P_3(x) = %s$' % (d1 + 2)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True $P_2(x) + P_4(x) = %s$' % d2
    th_da_1_s = '$P_2(x) + P_4(x) = -%s$' % d2
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Tổng $P_1(x) + P_2(x) + P_3(x) + P_4(x)$ là một đa thức không phụ thuộc vào biến $x$'
    vd_da_1_s = 'Tổng $P_1(x) + P_2(x) + P_3(x) + P_4(x)$ là một đa thức bậc $5$'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Giá trị của biểu thức $P_1(x) - P_2(x) + P_3(x) - P_4(x)$ tại $x = 2026$ bằng $%s$' % hieu_4
    vdc_da_1_s = 'Giá trị của biểu thức $P_1(x) - P_2(x) + P_3(x) - P_4(x)$ tại $x = 2026$ bằng $%s$' % tong_4
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Ta có $P_1(x) + P_3(x) = (%s - %s)x^5 + (%s + %s)x^3 + (%s - %s)x + (%s + %s) = %s$.''' % (k1, k1, k2, abs(k2), k3, k3, c1, c3, d1))
    loigiai_th_1 = ('''Ta có $P_2(x) + P_4(x) = (-%s + %s)x^5 + (%s + %s)x^2 + (-%s + %s)x + (%s + (%s)) = %s$.''' % (m1, m1, abs(m2), m2, k3, k3, c2, c4, d2))
    loigiai_vd_1 = ('''Áp dụng tính chất giao hoán và kết hợp của phép cộng đa thức:\\\\* $P_1(x) + P_2(x) + P_3(x) + P_4(x) = [P_1(x) + P_3(x)] + [P_2(x) + P_4(x)] = %s + %s = %s$ (không phụ thuộc vào biến $x$).''' % (d1, d2, tong_4))
    loigiai_vdc_1 = ('''Ta có $P_1(x) - P_2(x) + P_3(x) - P_4(x) = [P_1(x) + P_3(x)] - [P_2(x) + P_4(x)] = %s - %s = %s$ với mọi $x$.\\\\* Vậy tại $x = 2026$, giá trị của biểu thức bằng $%s$.''' % (d1, d2, hieu_4, hieu_4))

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
