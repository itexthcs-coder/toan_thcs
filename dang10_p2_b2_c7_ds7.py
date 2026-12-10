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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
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
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def vn_num(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def fmt_frac(f):
    if f.denominator == 1:
        return str(f.numerator)
    if f.numerator < 0:
        return '-\\frac{%s}{%s}' % (abs(f.numerator), f.denominator)
    return '\\frac{%s}{%s}' % (f.numerator, f.denominator)

def fmt_term(coef, deg, var='x', is_first=False):
    if coef == 0:
        return ''
    if isinstance(coef, Fraction):
        sign = '-' if coef < 0 else ('+' if not is_first else '')
        ac = abs(coef)
        if deg == 0:
            c_str = fmt_frac(ac)
        elif ac == 1:
            c_str = ''
        else:
            c_str = fmt_frac(ac)
    else:
        sign = '-' if coef < 0 else ('+' if not is_first else '')
        ac = abs(coef)
        if deg == 0:
            c_str = vn_num(ac)
        elif ac == 1:
            c_str = ''
        else:
            c_str = vn_num(ac)
    if deg == 0:
        v_str = ''
    elif deg == 1:
        v_str = var
    else:
        v_str = '%s^%s' % (var, deg)
    if is_first:
        return '%s%s%s' % (sign, c_str, v_str)
    else:
        return ' %s %s%s' % (sign, c_str, v_str)

def fmt_poly(terms, var='x', is_first=True):
    res = ''
    first = is_first
    for coef, deg in terms:
        if coef != 0:
            res += fmt_term(coef, deg, var, is_first=first)
            first = False
    return res if res else '0'

def bt_dang10_p2_b2_c7_ds7(self):
    # Dạng 10: Đa thức chứa tham số m
    m0 = random.randint(2, 6)
    b = random.randint(2, 7)
    c = random.randint(3, 9)
    d = random.randint(1, 5)
    # H(x) = (m - m0)x^3 + b*x^2 - c*x + d
    # Để x = 1 là nghiệm: (m - m0) + b - c + d = 0 => m = m0 - b + c - d
    m_nghiem = m0 - b + c - d

    str_H = '(m - %s)x^3 + %sx^2 - %sx + %s' % (m0, b, c, d)
    str_H_sub = fmt_poly([(b, 2), (-c, 1), (d, 0)])

    noidungcauhoi = ('''Cho đa thức $H(x) = %s$ (với $m$ là tham số).''' % str_H)

    nb_da_1_d = '\\True Nếu $m = %s$, đa thức $H(x)$ có bậc là $3$ và hệ số cao nhất là $1$' % (m0 + 1)
    nb_da_1_s = 'Nếu $m = %s$, đa thức $H(x)$ có bậc là $3$ và hệ số cao nhất là $%s$' % (m0 + 1, m0 + 1)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Khi $m = %s$, hệ số của $x^3$ là $%s - %s = 1 \\neq 0$ nên $H(x) = x^3 + %s$ có bậc là $3$ và hệ số cao nhất là $1$.'''
                    % (m0 + 1, m0 + 1, m0, str_H_sub))
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Nếu $m = %s$, đa thức $H(x)$ trở thành tam thức bậc hai $%s$' % (m0, str_H_sub)
    th_da_1_s = 'Với mọi giá trị của $m$, đa thức $H(x)$ luôn có bậc là $3$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Khi $m = %s$, hệ số của $x^3$ là $%s - %s = 0$, khi đó $H(x) = 0 \\cdot x^3 + %s = %s$ là một tam thức bậc hai.'''
                    % (m0, m0, m0, str_H_sub, str_H_sub))
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Với mọi giá trị của $m$, hệ số tự do của $H(x)$ luôn bằng $%s$' % d
    vd_da_1_s = 'Hệ số tự do của $H(x)$ phụ thuộc vào tham số $m$'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Hạng tử không chứa biến $x$ của đa thức $H(x)$ là $%s$ (không phụ thuộc vào $m$) nên hệ số tự do luôn bằng $%s$.'''
                    % (d, d))
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_s = '\\True Khi $m = %s$ thì $x = 1$ là một nghiệm của đa thức $H(x)$' % m_nghiem
    vdc_da_1_d = 'Không có giá trị nào của $m$ để $x = 1$ là nghiệm của đa thức $H(x)$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Để $x = 1$ là nghiệm của $H(x)$ thì $H(1) = 0 \\Leftrightarrow (m - %s) \\cdot 1^3 + %s \\cdot 1^2 - %s \\cdot 1 + %s = 0 \\Leftrightarrow m - %s + %s = 0 \\Leftrightarrow m = %s$.\\\\
    Vậy tồn tại giá trị $m = %s$ để $x = 1$ là nghiệm của đa thức $H(x)$.'''
                     % (m0, b, c, d, m0, b - c + d, m_nghiem, m_nghiem))
    list_vdc_2 = [loigiai_vdc_1]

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

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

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
