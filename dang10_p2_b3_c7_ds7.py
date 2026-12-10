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

def bt_dang10_p2_b3_c7_ds7(self):
    # Dạng 10: Tham số m, n để tổng hoặc hiệu hai đa thức có bậc cho trước
    k = random.choice([2, 3, 4])
    q4 = random.choice([3, 4, 5])
    p3 = random.choice([2, 3, 4])
    p2 = random.choice([4, 5, 6])

    m_triet_tieu = k - q4
    n_triet_tieu = -1 - p3
    m_hieu = k + q4
    n_hieu = p3 - 1

    P_tex = '(m - %s)x^4 + %sx^3 - %sx^2 + x - 4' % (k, p3, p2)
    Q_tex = '%sx^4 + (n + 1)x^3 + %sx^2 - 2x + 7' % (q4, p2)

    noidungcauhoi = ('''Cho hai đa thức $P(x) = %s$ và $Q(x) = %s$ (với $m, n$ là các hằng số). Xét tính đúng sai của các khẳng định sau:''' % (P_tex, Q_tex))

    nb_da_1_d = '\\True Hệ số của $x^4$ trong đa thức $P(x) + Q(x)$ là $m + %s$' % (q4 - k)
    nb_da_1_s = 'Hệ số của $x^4$ trong đa thức $P(x) + Q(x)$ là $m - %s$' % (k + q4)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Để đa thức $P(x) + Q(x)$ có bậc bằng $3$ thì $m = %s$ và $n \\neq %s$' % (m_triet_tieu, n_triet_tieu)
    th_da_1_s = 'Để đa thức $P(x) + Q(x)$ có bậc bằng $3$ thì $m = %s$ và $n = %s$' % (m_triet_tieu, n_triet_tieu)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Khi $m = %s$ và $n = %s$, đa thức $P(x) - Q(x)$ có bậc bằng $2$' % (m_hieu, n_hieu)
    vd_da_1_s = 'Khi $m = %s$ và $n = %s$, đa thức $P(x) - Q(x)$ có bậc bằng $3$' % (m_hieu, n_hieu)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Khi $m = %s$ và $n = %s$, đa thức $P(x) + Q(x)$ có bậc bằng $1$' % (m_triet_tieu, n_triet_tieu)
    vdc_da_1_s = 'Không tồn tại giá trị của $m, n$ để đa thức $P(x) + Q(x)$ có bậc bằng $1$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Ta có $P(x) + Q(x) = (m - %s + %s)x^4 + (%s + n + 1)x^3 + (-%s + %s)x^2 + (1 - 2)x + (-4 + 7) = (m + %s)x^4 + (n + %s)x^3 - x + 3$.\\\\* Vậy hệ số của $x^4$ là $m + %s$.''' % (k, q4, p3, p2, p2, q4 - k, p3 + 1, q4 - k))
    loigiai_th_1 = ('''Để $P(x) + Q(x)$ có bậc bằng $3$ thì hệ số của $x^4$ phải bằng $0$ và hệ số của $x^3$ phải khác $0$:\\\\* $m + %s = 0 \\Leftrightarrow m = %s$ và $n + %s \\neq 0 \\Leftrightarrow n \\neq %s$.''' % (q4 - k, m_triet_tieu, p3 + 1, n_triet_tieu))
    loigiai_vd_1 = ('''Ta có $P(x) - Q(x) = (m - %s)x^4 + (%s - n)x^3 - %sx^2 + 3x - 11$.\\\\* Khi $m = %s$ và $n = %s$ thì $P(x) - Q(x) = -%sx^2 + 3x - 11$ có bậc bằng $2$.''' % (k + q4, p3 - 1, 2 * p2, m_hieu, n_hieu, 2 * p2))
    loigiai_vdc_1 = ('''Khi $m = %s$ và $n = %s$, cả hệ số của $x^4$ và $x^3$ trong $P(x) + Q(x)$ đều bằng $0$, khi đó $P(x) + Q(x) = -x + 3$ có bậc bằng $1$.''' % (m_triet_tieu, n_triet_tieu))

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
