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

def bt_dang4_p2_b3_c7_ds7(self):
    # Dạng 4: Cộng, trừ đa thức với hệ số phân số
    p3 = Rational(random.choice([1, 3]), 4)
    q3 = Rational(1, 1) - p3  # Tổng hệ số x^3 bằng 1

    p2 = Rational(-1, 2)
    q2 = Rational(random.choice([3, 5]), 2)  # Tổng hệ số x^2 là số nguyên

    p1 = Rational(2, 5)
    q1 = Rational(-7, 5)  # Tổng hệ số x là -1

    p0 = random.choice([-2, -1, 1])
    q0 = random.choice([2, 3, 4])

    s3, s2, s1, s0 = p3 + q3, p2 + q2, p1 + q1, p0 + q0
    d3, d2, d1, d0 = p3 - q3, p2 - q2, p1 - q1, p0 - q0

    val_m1 = s3 * (-1)**3 + s2 * (-1)**2 + s1 * (-1) + s0

    P_tex = poly_to_tex([(p3, 3), (p2, 2), (p1, 1), (p0, 0)])
    Q_tex = poly_to_tex([(q3, 3), (q2, 2), (q1, 1), (q0, 0)])
    Sum_tex = poly_to_tex([(s3, 3), (s2, 2), (s1, 1), (s0, 0)])
    Diff_tex = poly_to_tex([(d3, 3), (d2, 2), (d1, 1), (d0, 0)])

    noidungcauhoi = ('''Cho hai đa thức $P(x) = %s$ và $Q(x) = %s$. Xét tính đúng sai của các khẳng định sau:''' % (P_tex, Q_tex))

    nb_da_1_d = '\\True Tổng $P(x) + Q(x) = %s$' % Sum_tex
    nb_da_1_s = 'Tổng $P(x) + Q(x) = %s$' % poly_to_tex([(s3, 3), (p2 - q2, 2), (s1, 1), (s0, 0)])
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Hiệu $P(x) - Q(x) = %s$' % Diff_tex
    th_da_1_s = 'Hiệu $P(x) - Q(x) = %s$' % poly_to_tex([(d3, 3), (d2, 2), (p1 + q1, 1), (d0, 0)])
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Đa thức $P(x) + Q(x)$ có tất cả các hệ số đều là số nguyên'
    vd_da_1_s = 'Đa thức $P(x) + Q(x)$ có hệ số của $x^2$ là phân số tối giản với mẫu số bằng $2$'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Giá trị của đa thức $P(x) + Q(x)$ tại $x = -1$ bằng $%s$' % val_m1
    vdc_da_1_s = 'Giá trị của đa thức $P(x) + Q(x)$ tại $x = -1$ bằng $%s$' % (val_m1 - 2)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Nhóm các hạng tử cùng bậc và cộng các phân số cùng mẫu:\\\\* $P(x) + Q(x) = \\left(%s + %s\\right)x^3 + \\left(%s + %s\\right)x^2 + \\left(%s %s\\right)x + (%s + %s) = %s$.''' % (fmt_dec(p3), fmt_dec(q3), fmt_dec(p2), fmt_dec(q2), fmt_dec(p1), fmt_dec(q1), p0, q0, Sum_tex))
    loigiai_th_1 = ('''Bỏ dấu ngoặc và trừ các hạng tử cùng bậc:\\\\* $P(x) - Q(x) = \\left(%s - %s\\right)x^3 + \\left(%s - %s\\right)x^2 + \\left(%s + %s\\right)x + (%s - %s) = %s$.''' % (fmt_dec(p3), fmt_dec(q3), fmt_dec(p2), fmt_dec(q2), fmt_dec(p1), fmt_dec(abs(q1)), p0, q0, Diff_tex))
    loigiai_vd_1 = ('''Đa thức $P(x) + Q(x) = %s$ có các hệ số là $%s; %s; %s; %s$, tất cả đều là các số nguyên.''' % (Sum_tex, s3, s2, s1, s0))
    loigiai_vdc_1 = ('''Thay $x = -1$ vào đa thức $P(x) + Q(x) = %s$, ta được:\\\\* $(-1)^3 + %s \\cdot (-1)^2 - (-1) + %s = -1 + %s + 1 + %s = %s$.''' % (Sum_tex, s2, s0, s2, s0, val_m1))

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
