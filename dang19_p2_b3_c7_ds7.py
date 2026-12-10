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

def bt_dang19_p2_b3_c7_ds7(self):
    # Dạng 19: Bài toán Dự trữ lương thực trong kho
    G0 = random.choice([120, 150, 180])
    a2 = random.choice([2, 3])
    n1 = random.choice([30, 35, 40])
    x1 = n1 - 15  # N1 - X1 = 15
    x0 = 30       # N(x) - X(x) = 15x - 30 => bằng 0 tại x = 2

    T_const = G0 - x0
    val_10 = 15 * 10 + T_const

    N_tex = poly_to_tex([(a2, 2), (n1, 1)])
    X_tex = poly_to_tex([(a2, 2), (x1, 1), (x0, 0)])
    Diff_tex = poly_to_tex([(15, 1), (-x0, 0)])
    T_tex = poly_to_tex([(15, 1), (T_const, 0)])

    noidungcauhoi = ('''Một kho dự trữ gạo đầu vụ có sẵn $%s\\text{ tấn}$ gạo. Trong $x$ tuần tiếp theo ($0 < x \\le 12$), tổng lượng gạo nhập thêm từ các nhà máy xay xát sau $x$ tuần được biểu diễn bởi đa thức $N(x) = %s$ (tấn), đồng thời tổng lượng gạo xuất bán ra thị trường sau $x$ tuần được biểu diễn bởi đa thức $X(x) = %s$ (tấn). Xét tính đúng sai của các khẳng định sau:''' % (G0, N_tex, X_tex))

    nb_da_1_d = '\\True Đa thức biểu thị lượng gạo chênh lệch giữa nhập và xuất sau $x$ tuần là $N(x) - X(x) = %s$ (tấn)' % Diff_tex
    nb_da_1_s = 'Đa thức biểu thị lượng gạo chênh lệch giữa nhập và xuất sau $x$ tuần là $N(x) - X(x) = %s$ (tấn)' % poly_to_tex([(15, 1), (x0, 0)])
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Đa thức biểu thị tổng lượng gạo tồn kho thực tế sau $x$ tuần là $T(x) = %s$ (tấn)' % T_tex
    th_da_1_s = 'Đa thức biểu thị tổng lượng gạo tồn kho thực tế sau $x$ tuần là $T(x) = %s$ (tấn)' % poly_to_tex([(15, 1), (G0 + x0, 0)])
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Sau $2\\text{ tuần}$, lượng gạo trong kho vẫn giữ nguyên là $%s\\text{ tấn}$' % G0
    vd_da_1_s = 'Sau $2\\text{ tuần}$, lượng gạo trong kho tăng thêm $30\\text{ tấn}$'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Sau $10\\text{ tuần}$, lượng gạo tồn kho đạt $%s\\text{ tấn}$' % val_10
    vdc_da_1_s = 'Sau $10\\text{ tuần}$, lượng gạo tồn kho đạt $%s\\text{ tấn}$' % (val_10 + 30)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Ta có $N(x) - X(x) = (%s) - (%s) = %s$ (tấn).''' % (N_tex, X_tex, Diff_tex))
    loigiai_th_1 = ('''Lượng gạo tồn kho thực tế bằng lượng gạo ban đầu cộng với phần chênh lệch nhập xuất:\\\\* $T(x) = %s + (%s) = %s$ (tấn).''' % (G0, Diff_tex, T_tex))
    loigiai_vd_1 = ('''Thay $x = 2$ vào $T(x) = %s$, ta được $T(2) = 15 \\cdot 2 + %s = %s$ (tấn), bằng đúng lượng gạo ban đầu.''' % (T_tex, T_const, G0))
    loigiai_vdc_1 = ('''Thay $x = 10$ vào $T(x) = %s$, ta được $T(10) = 15 \\cdot 10 + %s = %s$ (tấn).''' % (T_tex, T_const, val_10))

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
