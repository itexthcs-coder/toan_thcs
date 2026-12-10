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

def bt_dang1_p2_b3_c7_ds7(self):
    # Dạng 1: Cộng hai đa thức một biến và nhận diện bậc, hệ số
    a4 = random.choice([i for i in range(-6, 7) if i != 0])
    a3 = random.choice([i for i in range(-8, 9) if i != 0])
    a2 = random.choice([i for i in range(-7, 8) if i != 0])
    a1 = random.choice([i for i in range(-9, 10) if i != 0])
    a0 = random.choice([i for i in range(-9, 10) if i != 0])

    b4 = -a4  # Triệt tiêu bậc 4
    b3 = random.choice([i for i in range(-8, 9) if i != 0 and i != -a3])
    b2 = -a2  # Triệt tiêu bậc 2
    b1 = random.choice([i for i in range(-9, 10) if i != 0 and i != -a1])
    b0 = random.choice([i for i in range(-9, 10) if i != 0 and i != -a0])

    s3 = a3 + b3
    s1 = a1 + b1
    s0 = a0 + b0
    tong_hs = s3 + s1 + s0

    P_tex = poly_to_tex([(a4, 4), (a3, 3), (a2, 2), (a1, 1), (a0, 0)])
    Q_tex = poly_to_tex([(b4, 4), (b3, 3), (b2, 2), (b1, 1), (b0, 0)])
    M_tex = poly_to_tex([(s3, 3), (s1, 1), (s0, 0)])
    M_sai_tex = poly_to_tex([(s3, 3), (a2 - b2, 2), (s1, 1), (s0, 0)])

    noidungcauhoi = ('''Cho hai đa thức $P(x) = %s$ và $Q(x) = %s$. Xét tính đúng sai của các khẳng định sau:''' % (P_tex, Q_tex))

    nb_da_1_d = '\\True Tổng $P(x) + Q(x)$ là một đa thức bậc $3$'
    nb_da_1_s = 'Tổng $P(x) + Q(x)$ là một đa thức bậc $4$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Hệ số của $x^2$ trong đa thức $P(x) + Q(x)$ bằng $0$'
    th_da_1_s = 'Hệ số của $x^2$ trong đa thức $P(x) + Q(x)$ bằng $%s$' % (2 * a2)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Đa thức $M(x) = P(x) + Q(x)$ sau khi thu gọn là $M(x) = %s$' % M_tex
    vd_da_1_s = 'Đa thức $M(x) = P(x) + Q(x)$ sau khi thu gọn là $M(x) = %s$' % M_sai_tex
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Tổng các hệ số của đa thức $P(x) + Q(x)$ bằng $%s$' % tong_hs
    vdc_da_1_s = 'Tổng các hệ số của đa thức $P(x) + Q(x)$ bằng $%s$' % (tong_hs + 4)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Ta có $M(x) = P(x) + Q(x) = (%s) + (%s) = %s$.\\\\* Đa thức $M(x)$ có hạng tử bậc cao nhất là $%sx^3$ nên có bậc là $3$.''' % (P_tex, Q_tex, M_tex, s3))
    loigiai_th_1 = ('''Trong tổng $P(x) + Q(x)$, nhóm các hạng tử bậc $2$ ta được $(%sx^2) + (%sx^2) = 0x^2$.\\\\* Vậy hệ số của $x^2$ trong đa thức $P(x) + Q(x)$ bằng $0$.''' % (a2, b2))
    loigiai_vd_1 = ('''Thực hiện bỏ dấu ngoặc và nhóm các hạng tử cùng bậc:\\\\* $M(x) = (%s + %s)x^4 + (%s + %s)x^3 + (%s + %s)x^2 + (%s + %s)x + (%s + %s) = %s$.''' % (a4, b4, a3, b3, a2, b2, a1, b1, a0, b0, M_tex))
    loigiai_vdc_1 = ('''Đa thức thu gọn $M(x) = %s$ có các hệ số là $%s$, $%s$ và $%s$.\\\\* Tổng các hệ số của đa thức $P(x) + Q(x)$ là $(%s) + (%s) + (%s) = %s$.''' % (M_tex, s3, s1, s0, s3, s1, s0, tong_hs))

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

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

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
