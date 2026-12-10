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

def bt_dang12_p2_b2_c7_ds7(self):
    # Dạng 12: Xác định các hệ số a, b, c của tam thức bậc hai G(x) = ax^2 + bx + c
    a = random.choice([2, 3, 4])
    b = random.choice([-3, -2, -1, 1, 2, 3])
    c = random.choice([-5, -4, -3, -2, 2, 3, 4, 5])

    g0 = c
    g1 = a + b + c
    gm1 = a - b + c
    g2 = 4 * a + 2 * b + c

    str_G = fmt_poly([(a, 2), (b, 1), (c, 0)])

    noidungcauhoi = ('''Cho đa thức $G(x) = ax^2 + bx + c$ ($a \\neq 0$) thỏa mãn $G(0) = %s$, $G(1) = %s$ và $G(-1) = %s$.'''
                     % (g0, g1, gm1))

    nb_da_1_d = '\\True Hệ số tự do $c$ của đa thức $G(x)$ bằng $%s$' % c
    nb_da_1_s = 'Hệ số tự do $c$ của đa thức $G(x)$ bằng $%s$' % g1
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Thay $x = 0$ vào $G(x)$, ta có $G(0) = a \\cdot 0^2 + b \\cdot 0 + c = c$. Mà $G(0) = %s$ nên $c = %s$.'''
                    % (g0, c))
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Ta có $a + b = %s$ và $a - b = %s$' % (a + b, a - b)
    th_da_1_s = 'Ta có $a + b = %s$ và $a - b = %s$' % (g1, gm1)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Với $c = %s$, ta có:\\\\
    $G(1) = a + b + (%s) = %s \\Rightarrow a + b = %s$.\\\\
    $G(-1) = a - b + (%s) = %s \\Rightarrow a - b = %s$.'''
                    % (c, c, g1, a + b, c, gm1, a - b))
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Đa thức cần tìm là $G(x) = %s$' % str_G
    vd_da_1_s = 'Đa thức cần tìm là $G(x) = %s$' % fmt_poly([(a, 2), (-b, 1), (c, 0)])
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Cộng vế theo vế hai đẳng thức $a + b = %s$ và $a - b = %s$, ta được $2a = %s \\Rightarrow a = %s$.\\\\
    Suy ra $b = %s - %s = %s$. Vậy $G(x) = %s$.'''
                    % (a + b, a - b, 2 * a, a, a + b, a, b, str_G))
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Giá trị của $G(2)$ bằng $%s$' % g2
    vdc_da_1_s = 'Giá trị của $G(2)$ bằng $%s$' % (g2 - 2 * a)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Thay $x = 2$ vào $G(x) = %s$, ta được:\\\\
    $G(2) = %s \\cdot 2^2 + (%s) \\cdot 2 + (%s) = %s + (%s) + (%s) = %s$.'''
                     % (str_G, a, b, c, 4 * a, 2 * b, c, g2))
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
