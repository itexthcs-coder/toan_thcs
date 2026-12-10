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

def bt_dang9_p2_b3_c7_ds7(self):
    # Dạng 9: Tìm đa thức chưa biết dạng M(x) - Y(x) = N(x)
    m3, m2, m1, m0 = random.choice([5, 6, 7]), random.choice([-5, -4, -3]), random.choice([6, 7, 8]), random.choice([-6, -5, -4])
    n3, n2, n1, n0 = random.choice([1, 2, 3]), m2, random.choice([2, 3, 4]), random.choice([2, 3, 4])

    y3, y1, y0 = m3 - n3, m1 - n1, m0 - n0
    val_1 = y3 + y1 + y0  # Đảm bảo khác 0

    M_tex = poly_to_tex([(m3, 3), (m2, 2), (m1, 1), (m0, 0)])
    N_tex = poly_to_tex([(n3, 3), (n2, 2), (n1, 1), (n0, 0)])
    Y_tex = poly_to_tex([(y3, 3), (y1, 1), (y0, 0)])

    noidungcauhoi = ('''Cho hai đa thức $M(x) = %s$ và $N(x) = %s$. Tìm đa thức $Y(x)$ thỏa mãn $M(x) - Y(x) = N(x)$. Xét tính đúng sai của các khẳng định sau:''' % (M_tex, N_tex))

    nb_da_1_d = '\\True Ta có $Y(x) = M(x) - N(x)$'
    nb_da_1_s = 'Ta có $Y(x) = M(x) + N(x)$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Đa thức $Y(x)$ có bậc là $3$'
    th_da_1_s = 'Đa thức $Y(x)$ có bậc là $2$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Đa thức $Y(x) = %s$' % Y_tex
    vd_da_1_s = 'Đa thức $Y(x) = %s$' % poly_to_tex([(y3, 3), (2 * m2, 2), (y1, 1), (y0, 0)])
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Giá trị của $Y(1)$ bằng $%s$, nên $x = 1$ không là nghiệm của đa thức $Y(x)$' % val_1
    vdc_da_1_s = 'Đa thức $Y(x)$ có nghiệm là $x = 1$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Muốn tìm đa thức trừ $Y(x)$, ta lấy đa thức bị trừ $M(x)$ trừ đi hiệu $N(x)$: $Y(x) = M(x) - N(x)$.''')
    loigiai_th_1 = ('''Ta có $Y(x) = M(x) - N(x) = %s$, hạng tử bậc cao nhất là $%sx^3$ nên đa thức $Y(x)$ có bậc là $3$.''' % (Y_tex, y3))
    loigiai_vd_1 = ('''Thực hiện phép trừ: $Y(x) = (%s) - (%s) = %s$.''' % (M_tex, N_tex, Y_tex))
    loigiai_vdc_1 = ('''Thay $x = 1$ vào $Y(x) = %s$, ta được $Y(1) = %s + %s + (%s) = %s \\neq 0$. Vậy $x = 1$ không phải là nghiệm của đa thức $Y(x)$.''' % (Y_tex, y3, y1, y0, val_1))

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
