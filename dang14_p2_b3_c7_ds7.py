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

def bt_dang14_p2_b3_c7_ds7(self):
    # Dạng 14: Chứng minh giá trị của biểu thức đa thức không phụ thuộc vào biến
    a4 = random.choice([3, 4, 5])
    b4 = random.choice([1, 2])
    c4 = a4 - b4

    b3 = random.choice([2, 3])
    c3 = -b3

    a2 = random.choice([-6, -5, -4])
    b2 = random.choice([-4, -3])
    c2 = a2 - b2

    a1 = random.choice([6, 7, 8])
    b1 = random.choice([2, 3])
    c1 = a1 - b1

    a0 = random.choice([-4, -3, -2])
    const_val = random.choice([5, 6, 7, 8, 9])
    c0 = a0 - const_val  # a0 - c0 = const_val

    P1 = poly_to_tex([(a4, 4), (a2, 2), (a1, 1), (a0, 0)])
    P2 = poly_to_tex([(b4, 4), (b3, 3), (b2, 2), (b1, 1)])
    P3 = poly_to_tex([(c4, 4), (c3, 3), (c2, 2), (c1, 1), (c0, 0)])

    noidungcauhoi = ('''Xét đa thức $K(x) = (%s) - (%s) - (%s)$. Xét tính đúng sai của các khẳng định sau:''' % (P1, P2, P3))

    nb_da_1_d = '\\True Sau khi bỏ dấu ngoặc và nhóm các hạng tử cùng bậc, tất cả các hạng tử chứa biến $x$ đều có tổng hệ số bằng $0$'
    nb_da_1_s = 'Sau khi thu gọn, đa thức $K(x)$ vẫn còn chứa hạng tử bậc nhất của biến $x$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Đa thức $K(x)$ thu gọn bằng $%s$' % const_val
    th_da_1_s = 'Đa thức $K(x)$ thu gọn bằng $%s$' % (a0 + c0)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Giá trị của $K(x)$ tại $x = -99$ bằng giá trị của $K(x)$ tại $x = 99$'
    vd_da_1_s = 'Giá trị của $K(x)$ tại $x = -99$ lớn hơn giá trị của $K(x)$ tại $x = 99$'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Với mọi giá trị thực của $x$, đa thức $K(x)$ không có nghiệm'
    vdc_da_1_s = 'Đa thức $K(x)$ có nghiệm duy nhất là $x = %s$' % const_val
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Bỏ dấu ngoặc và nhóm các hạng tử cùng bậc:\\\\* $K(x) = (%s - %s - %s)x^4 + (-%s + %s)x^3 + (%s - (%s) - (%s))x^2 + (%s - %s - %s)x + (%s - (%s)) = 0x^4 + 0x^3 + 0x^2 + 0x + %s$.''' % (a4, b4, c4, b3, abs(c3), a2, b2, c2, a1, b1, c1, a0, c0, const_val))
    loigiai_th_1 = ('''Từ kết quả trên, đa thức $K(x)$ thu gọn thành hằng số $K(x) = %s$.''' % const_val)
    loigiai_vd_1 = ('''Vì $K(x) = %s$ không phụ thuộc vào biến $x$ nên $K(-99) = %s$ và $K(99) = %s$, hai giá trị này bằng nhau.''' % (const_val, const_val, const_val))
    loigiai_vdc_1 = ('''Vì $K(x) = %s \\neq 0$ với mọi số thực $x$ nên đa thức $K(x)$ vô nghiệm.''' % const_val)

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
