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

def bt_dang20_p2_b3_c7_ds7(self):
    # Dạng 20: Chế tạo hộp giấy không nắp từ tấm bìa hình vuông (kèm hình vẽ TikZ)
    h = random.choice([3, 4, 5])  # Cạnh hình vuông nhỏ cắt bỏ (cm)
    two_h = 2 * h
    dt_4goc = 4 * h * h

    # V(x) = h*(x - 2h)^2 = h*x^2 - 4h^2*x + 4h^3
    v2 = h
    v1 = -4 * h * h
    v0 = 4 * (h ** 3)
    V_tex = poly_to_tex([(v2, 2), (v1, 1), (v0, 0)])

    x_test = two_h + 10  # Ví dụ h=4 => x_test = 18
    V_test = h * (10 ** 2)

    tikz_fig = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.75, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (4,4);\n'
        '\\draw[line width=1pt, dashed] (0.8,0.8) rectangle (3.2,3.2);\n'
        '\\draw[line width=1pt] (0.8,0)--(0.8,0.8)--(0,0.8);\n'
        '\\draw[line width=1pt] (3.2,0)--(3.2,0.8)--(4,0.8);\n'
        '\\draw[line width=1pt] (0.8,4)--(0.8,3.2)--(0,3.2);\n'
        '\\draw[line width=1pt] (3.2,4)--(3.2,3.2)--(4,3.2);\n'
        '\\node[above] at (2,4) {$x$};\n'
        '\\node[left] at (0,0.4) {$%s$};\n'
        '\\node[below] at (0.4,0) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (h, h)

    noidungcauhoi = ('''Từ một tấm bìa cứng hình vuông có cạnh bằng $x\\text{ (cm)}$ ($x > %s$), người ta cắt bỏ ở bốn góc bốn hình vuông nhỏ bằng nhau có cạnh là $%s\\text{ cm}$, rồi gấp các mép lại để tạo thành một chiếc hộp giấy hình hộp chữ nhật không nắp như hình vẽ minh họa.
%s
Xét tính đúng sai của các khẳng định sau:''' % (two_h, h, tikz_fig))

    nb_da_1_d = '\\True Mặt đáy của chiếc hộp giấy là hình vuông có cạnh bằng $(x - %s)\\text{ cm}$' % two_h
    nb_da_1_s = 'Mặt đáy của chiếc hộp giấy là hình vuông có cạnh bằng $(x - %s)\\text{ cm}$' % h
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Đa thức biểu thị thể tích của chiếc hộp giấy là $V(x) = %s\\text{ (cm}^3\\text{)}$' % V_tex
    th_da_1_s = 'Đa thức biểu thị thể tích của chiếc hộp giấy là $V(x) = %s\\text{ (cm}^3\\text{)}$' % poly_to_tex([(v2, 2), (-two_h * h, 1), (h**3, 0)])
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Tổng diện tích của bốn hình vuông nhỏ bị cắt bỏ ở bốn góc là $%s\\text{ cm}^2$' % dt_4goc
    vd_da_1_s = 'Tổng diện tích của bốn hình vuông nhỏ bị cắt bỏ ở bốn góc là $%s\\text{ cm}^2$' % (h * h)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Nếu sử dụng tấm bìa có cạnh $x = %s\\text{ cm}$ thì thể tích chiếc hộp tạo thành là $%s\\text{ cm}^3$' % (x_test, V_test)
    vdc_da_1_s = 'Nếu sử dụng tấm bìa có cạnh $x = %s\\text{ cm}$ thì thể tích chiếc hộp tạo thành là $%s\\text{ cm}^3$' % (x_test, V_test + 100)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Mỗi cạnh của tấm bìa ban đầu bị cắt bớt $%s\\text{ cm}$ ở mỗi đầu nên cạnh của mặt đáy hình vuông còn lại là $x - 2 \\cdot %s = x - %s\\text{ (cm)}$.''' % (h, h, two_h))
    loigiai_th_1 = ('''Chiếc hộp có chiều cao là $%s\\text{ cm}$ và đáy là hình vuông cạnh $(x - %s)\\text{ cm}$ nên thể tích là:\\\\* $V(x) = %s(x - %s)^2 = %s(x^2 - %sx + %s) = %s\\text{ (cm}^3\\text{)}$.''' % (h, two_h, h, two_h, h, 2 * two_h, two_h**2, V_tex))
    loigiai_vd_1 = ('''Mỗi hình vuông nhỏ ở góc có diện tích là $%s^2 = %s\\text{ (cm}^2\\text{)}$, nên tổng diện tích bốn góc bị cắt bỏ là $4 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.''' % (h, h**2, h**2, dt_4goc))
    loigiai_vdc_1 = ('''Thay $x = %s$ vào $V(x)$, ta được $V(%s) = %s \\cdot (%s - %s)^2 = %s \\cdot 10^2 = %s\\text{ (cm}^3\\text{)}$.''' % (x_test, x_test, h, x_test, two_h, h, V_test))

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
