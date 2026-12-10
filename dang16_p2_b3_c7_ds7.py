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

def bt_dang16_p2_b3_c7_ds7(self):
    # Dạng 16: Bài toán Kinh tế - Doanh thu, Chi phí, Lợi nhuận
    r2 = Decimal('-0.5')
    r1 = Decimal(random.choice([16, 18, 20]))
    c2 = Decimal('0.3')
    c1 = Decimal(random.choice([4, 6]))
    c0 = Decimal(random.choice([15, 20, 25]))

    l2 = float(r2 - c2)  # -0.8
    l1 = float(r1 - c1)  # 12 hoặc 14...
    l0 = float(-c0)

    val_5 = float(Decimal(str(l2)) * 25 + Decimal(str(l1)) * 5 + Decimal(str(l0)))
    val_10 = float(Decimal(str(l2)) * 100 + Decimal(str(l1)) * 10 + Decimal(str(l0)))

    R_tex = poly_to_tex([(float(r2), 2), (float(r1), 1)])
    C_tex = poly_to_tex([(float(c2), 2), (float(c1), 1), (float(c0), 0)])
    L_tex = poly_to_tex([(l2, 2), (l1, 1), (l0, 0)])

    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        'Chỉ tiêu tài chính & Đa thức biểu diễn (triệu đồng) \\\\ \n'
        '\\hline\n'
        'Tổng doanh thu $R(x)$ & $%s$ \\\\ \n'
        '\\hline\n'
        'Tổng chi phí $C(x)$ & $%s$ \\\\ \n'
        '\\hline\n'
        'Lợi nhuận $L(x) = R(x) - C(x)$ & $%s$ \\\\ \n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (R_tex, C_tex, L_tex)

    noidungcauhoi = ('''Một xưởng thủ công sản xuất sản phẩm gốm sứ. Trong một tháng, tổng doanh thu (tính theo triệu đồng) khi bán được $x$ trăm sản phẩm được biểu diễn bởi đa thức $R(x) = %s$, trong khi tổng chi phí sản xuất (tính theo triệu đồng) được biểu diễn bởi đa thức $C(x) = %s$ (với $x > 0$). Biết lợi nhuận $L(x)$ bằng doanh thu trừ đi chi phí. Xét tính đúng sai của các khẳng định sau:''' % (R_tex, C_tex))

    nb_da_1_d = '\\True Đa thức biểu thị lợi nhuận thu được là $L(x) = %s$' % L_tex
    nb_da_1_s = 'Đa thức biểu thị lợi nhuận thu được là $L(x) = %s$' % poly_to_tex([(l2, 2), (l1, 1), (float(c0), 0)])
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Hạng tử tự do $-%s$ trong đa thức $L(x)$ biểu thị khoản lỗ cố định $%s$ triệu đồng nếu xưởng không bán được sản phẩm nào' % (fmt_dec(float(c0)), fmt_dec(float(c0)))
    th_da_1_s = 'Nếu xưởng không bán được sản phẩm nào ($x = 0$) thì xưởng hòa vốn (lợi nhuận bằng $0$)'
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Nếu xưởng sản xuất và bán được $500$ sản phẩm ($x = 5$) thì xưởng thu được lợi nhuận là $%s$ triệu đồng' % fmt_dec(val_5)
    vd_da_1_s = 'Nếu xưởng sản xuất và bán được $500$ sản phẩm ($x = 5$) thì xưởng thu được lợi nhuận là $%s$ triệu đồng' % fmt_dec(val_5 + float(2 * c0))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Tại mức sản lượng $x = 10$ (tức $1\\,000$ sản phẩm), xưởng thu được lợi nhuận là $%s$ triệu đồng' % fmt_dec(val_10)
    vdc_da_1_s = 'Tại mức sản lượng $x = 10$ (tức $1\\,000$ sản phẩm), doanh thu bằng đúng chi phí sản xuất'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    loigiai_nb_1 = ('''Ta có $L(x) = R(x) - C(x) = (%s) - (%s) = %s$.\\\\* Bảng tổng hợp các chỉ tiêu:
%s''' % (R_tex, C_tex, L_tex, tab_tex))
    loigiai_th_1 = ('''Khi $x = 0$, ta có $L(0) = -%s < 0$, biểu thị khoản chi phí cố định phải chịu (lỗ $%s$ triệu đồng) khi chưa bán được sản phẩm nào.''' % (fmt_dec(float(c0)), fmt_dec(float(c0))))
    loigiai_vd_1 = ('''Với $500$ sản phẩm ứng với $x = 5$, thay $x = 5$ vào $L(x)$:\\\\* $L(5) = (%s) \\cdot 5^2 + %s \\cdot 5 - %s = %s$ (triệu đồng).''' % (fmt_dec(l2), fmt_dec(l1), fmt_dec(float(c0)), fmt_dec(val_5)))
    loigiai_vdc_1 = ('''Tại $x = 10$, ta có $L(10) = (%s) \\cdot 10^2 + %s \\cdot 10 - %s = %s$ (triệu đồng).''' % (fmt_dec(l2), fmt_dec(l1), fmt_dec(float(c0)), fmt_dec(val_10)))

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
