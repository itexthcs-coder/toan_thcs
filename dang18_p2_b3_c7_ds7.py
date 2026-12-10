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

def bt_dang18_p2_b3_c7_ds7(self):
    # Dạng 18: Bài toán Vật lý - Chuyển động của hai thiết bị bay (drone)
    # S1(t) = 2t^2 + v1*t ; S2(t) = t^2 + v2*t
    # D(t) = S1(t) - S2(t) = t^2 - T_gap*t (với T_gap = v2 - v1 > 0)
    T_gap = random.choice([5, 6, 7, 8])
    v1 = random.choice([4, 5, 6])
    v2 = v1 + T_gap

    # Tại t = 2: D(2) = 4 - 2*T_gap < 0 => drone 2 xa hơn 2*T_gap - 4
    kc_t2 = 2 * T_gap - 4
    # Tại t = 10: D(10) = 100 - 10*T_gap > 0
    kc_t10 = 100 - 10 * T_gap

    S1_tex = poly_to_tex_t([(2, 2), (v1, 1)])
    S2_tex = poly_to_tex_t([(1, 2), (v2, 1)])
    D_tex = poly_to_tex_t([(1, 2), (-T_gap, 1)])

    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Thời điểm $t$ (giây) & $t = 2$ & $t = %s$ & $t = 10$ \\\\ \n'
        '\\hline\n'
        'Quãng đường $S_1(t)$ (m) & $%s$ & $%s$ & $%s$ \\\\ \n'
        '\\hline\n'
        'Quãng đường $S_2(t)$ (m) & $%s$ & $%s$ & $%s$ \\\\ \n'
        '\\hline\n'
        'Hiệu $D(t) = S_1(t) - S_2(t)$ & $-%s$ & $0$ & $%s$ \\\\ \n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (T_gap, 8 + 2 * v1, 2 * T_gap**2 + v1 * T_gap, 200 + 10 * v1,
         4 + 2 * v2, T_gap**2 + v2 * T_gap, 100 + 10 * v2,
         kc_t2, kc_t10)

    noidungcauhoi = ('''Hai thiết bị bay không người lái (drone) cùng xuất phát từ một trạm điều khiển và bay thẳng theo cùng một hướng để khảo sát địa hình. Quãng đường đi được (tính bằng mét) sau $t$ giây của drone thứ nhất là $S_1(t) = %s$, của drone thứ hai là $S_2(t) = %s$ (với $t \\ge 0$). Xét tính đúng sai của các khẳng định sau:''' % (S1_tex, S2_tex))

    nb_da_1_d = '\\True Tại thời điểm $t = 2\\text{ giây}$, drone thứ hai bay xa hơn drone thứ nhất $%s\\text{ mét}$' % kc_t2
    nb_da_1_s = 'Tại thời điểm $t = 2\\text{ giây}$, drone thứ nhất bay xa hơn drone thứ hai $%s\\text{ mét}$' % kc_t2
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Đa thức biểu thị độ chênh lệch quãng đường $D(t) = S_1(t) - S_2(t)$ là $D(t) = %s$' % D_tex
    th_da_1_s = 'Đa thức biểu thị độ chênh lệch quãng đường $D(t) = S_1(t) - S_2(t)$ là $D(t) = %s$' % poly_to_tex_t([(1, 2), (v1 + v2, 1)])
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Sau đúng $%s\\text{ giây}$ kể từ lúc xuất phát, hai drone gặp nhau trên không trung' % T_gap
    vd_da_1_s = 'Sau khi xuất phát, hai drone không bao giờ gặp lại nhau'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Tại thời điểm $t = 10\\text{ giây}$, khoảng cách giữa hai drone là $%s\\text{ mét}$' % kc_t10
    vdc_da_1_s = 'Tại thời điểm $t = 10\\text{ giây}$, khoảng cách giữa hai drone là $%s\\text{ mét}$' % (kc_t10 + 20)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Tại $t = 2$, $S_1(2) = 2 \\cdot 2^2 + %s \\cdot 2 = %s\\text{ (m)}$ và $S_2(2) = 2^2 + %s \\cdot 2 = %s\\text{ (m)}$.\\\\* Vậy drone thứ hai bay xa hơn drone thứ nhất $%s - %s = %s\\text{ (m)}$.''' % (v1, 8 + 2 * v1, v2, 4 + 2 * v2, 4 + 2 * v2, 8 + 2 * v1, kc_t2))
    loigiai_th_1 = ('''Ta có $D(t) = S_1(t) - S_2(t) = (%s) - (%s) = %s$.''' % (S1_tex, S2_tex, D_tex))
    loigiai_vd_1 = ('''Hai drone gặp nhau khi $D(t) = 0 \\Leftrightarrow t^2 - %st = 0 \\Leftrightarrow t(t - %s) = 0$.\\\\* Với $t > 0$, ta được $t = %s\\text{ (giây)}$.''' % (T_gap, T_gap, T_gap))
    loigiai_vdc_1 = ('''Bảng giá trị quãng đường tại các thời điểm:
%s
Tại $t = 10$, $D(10) = 10^2 - %s \\cdot 10 = %s\\text{ (m)}$. Vậy khoảng cách giữa hai drone là $%s\\text{ mét}$.''' % (tab_tex, T_gap, kc_t10, kc_t10))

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
