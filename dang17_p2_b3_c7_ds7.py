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

def bt_dang17_p2_b3_c7_ds7(self):
    # Dạng 17: Bài toán Hình học thực tiễn - Thiết kế khung tranh (kèm hình vẽ TikZ)
    d = random.choice([3, 4, 5])  # Bề rộng viền gỗ (cm)
    k = random.choice([2, 3])     # Chiều dài gấp k lần chiều rộng
    two_d = 2 * d

    # S1(x) = k*x^2
    # S2(x) = (x - 2d)(kx - 2d) = k*x^2 - 2d(k+1)x + 4d^2
    # S_vien(x) = S1(x) - S2(x) = 2d(k+1)x - 4d^2
    c1_s2 = -two_d * (k + 1)
    c0_s2 = two_d * two_d
    c1_sv = two_d * (k + 1)
    c0_sv = -two_d * two_d

    S1_tex = poly_to_tex([(k, 2)])
    S2_tex = poly_to_tex([(k, 2), (c1_s2, 1), (c0_s2, 0)])
    Sv_tex = poly_to_tex([(c1_sv, 1), (c0_sv, 0)])

    tikz_fig = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6,3.6);\n'
        '\\draw[line width=1pt] (0.7,0.7) rectangle (5.3,2.9);\n'
        '\\draw[line width=1pt, dashed] (0,1.8)--(0.7,1.8);\n'
        '\\draw[line width=1pt, dashed] (5.3,1.8)--(6,1.8);\n'
        '\\draw[line width=1pt, dashed] (3,0)--(3,0.7);\n'
        '\\draw[line width=1pt, dashed] (3,2.9)--(3,3.6);\n'
        '\\node[left] at (0,1.8) {$x$};\n'
        '\\node[above] at (3,3.6) {$%sx$};\n'
        '\\node[above] at (0.35,1.8) {$%s$};\n'
        '\\node[right] at (3,0.35) {$%s$};\n'
        '\\node at (3,1.8) {Phần kính};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (k, d, d)

    noidungcauhoi = ('''Một người thợ mộc làm một khung tranh hình chữ nhật có chiều rộng bên ngoài là $x\\text{ (cm)}$ ($x > %s$) và chiều dài bên ngoài gấp $%s$ lần chiều rộng. Phần viền gỗ xung quanh rộng đều $%s\\text{ cm}$ ở cả bốn cạnh, phần diện tích hình chữ nhật bên trong dùng để lắp kính như hình vẽ minh họa.
%s
Xét tính đúng sai của các khẳng định sau:''' % (two_d, k, d, tikz_fig))

    nb_da_1_d = '\\True Đa thức biểu thị diện tích toàn bộ khung tranh (tính cả viền gỗ) là $S_1(x) = %s\\text{ (cm}^2\\text{)}$' % S1_tex
    nb_da_1_s = 'Đa thức biểu thị diện tích toàn bộ khung tranh (tính cả viền gỗ) là $S_1(x) = %sx\\text{ (cm}^2\\text{)}$' % (2 * (k + 1))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Kích thước phần lắp kính bên trong có chiều rộng là $(x - %s)\\text{ cm}$ và chiều dài là $(%sx - %s)\\text{ cm}$' % (two_d, k, two_d)
    th_da_1_s = 'Kích thước phần lắp kính bên trong có chiều rộng là $(x - %s)\\text{ cm}$ và chiều dài là $(%sx - %s)\\text{ cm}$' % (d, k, d)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Đa thức biểu thị diện tích phần kính bên trong là $S_2(x) = %s\\text{ (cm}^2\\text{)}$' % S2_tex
    vd_da_1_s = 'Đa thức biểu thị diện tích phần kính bên trong là $S_2(x) = %s\\text{ (cm}^2\\text{)}$' % poly_to_tex([(k, 2), (c1_s2, 1), (-c0_s2, 0)])
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Đa thức biểu thị diện tích phần viền gỗ là một đa thức bậc nhất $S_{\\text{viền}}(x) = %s\\text{ (cm}^2\\text{)}$' % Sv_tex
    vdc_da_1_s = 'Đa thức biểu thị diện tích phần viền gỗ là một đa thức bậc hai có hệ số cao nhất bằng $%s$' % k
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Chiều rộng khung tranh là $x\\text{ (cm)}$, chiều dài là $%sx\\text{ (cm)}$ nên diện tích toàn bộ khung tranh là $S_1(x) = x \\cdot %sx = %s\\text{ (cm}^2\\text{)}$.''' % (k, k, S1_tex))
    loigiai_th_1 = ('''Vì viền gỗ rộng đều $%s\\text{ cm}$ ở cả hai đầu mỗi chiều nên chiều rộng phần kính là $x - 2 \\cdot %s = x - %s\\text{ (cm)}$ và chiều dài phần kính là $%sx - %s\\text{ (cm)}$.''' % (d, d, two_d, k, two_d))
    loigiai_vd_1 = ('''Diện tích phần kính bên trong là $S_2(x) = (x - %s)(%sx - %s) = %s\\text{ (cm}^2\\text{)}$.''' % (two_d, k, two_d, S2_tex))
    loigiai_vdc_1 = ('''Diện tích phần viền gỗ bằng hiệu diện tích toàn bộ khung tranh và diện tích phần kính:\\\\* $S_{\\text{viền}}(x) = S_1(x) - S_2(x) = %s - (%s) = %s\\text{ (cm}^2\\text{)}$, đây là một đa thức bậc nhất.''' % (S1_tex, S2_tex, Sv_tex))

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
