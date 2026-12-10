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

def bt_dang8_p2_b2_c7_ds7(self):
    # Dạng 8: Tam thức bậc hai có một nghiệm nguyên âm và một nghiệm phân số dương
    a = random.choice([2, 3, 4, 5])
    k = random.choice([2, 3, 4])
    # Nghiệm x1 = -k, x2 = 1/a => N(x) = a*(x + k)*(x - 1/a) = (x + k)*(a*x - 1) = a*x^2 + (a*k - 1)*x - k
    b_coef = a * k - 1
    c_coef = -k
    nghiem_duong = Fraction(1, a)

    str_N = fmt_poly([(a, 2), (b_coef, 1), (c_coef, 0)])

    noidungcauhoi = ('''Cho đa thức $N(x) = %s$.''' % str_N)

    nb_da_1_d = '\\True $N(-%s) = 0$ nên $x = -%s$ là một nghiệm của đa thức $N(x)$' % (k, k)
    nb_da_1_s = '$N(-%s) = %s$ nên $x = -%s$ không phải là nghiệm của đa thức $N(x)$' % (k, 2 * k, k)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Thay $x = -%s$ vào đa thức $N(x)$, ta được:\\\\
    $N(-%s) = %s \\cdot (-%s)^2 + %s \\cdot (-%s) - %s = %s - %s - %s = 0$.\\\\
    Vậy $x = -%s$ là một nghiệm của đa thức $N(x)$.'''
                    % (k, k, a, k, b_coef, k, k, a * k * k, b_coef * k, k, k))
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True $N(0) = -%s$ nên $x = 0$ không phải là nghiệm của đa thức $N(x)$' % k
    th_da_1_s = 'Đa thức $N(x)$ có nghiệm $x = 0$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Ta có $N(0) = %s \\cdot 0^2 + %s \\cdot 0 - %s = -%s \\neq 0$ (hệ số tự do khác $0$) nên $x = 0$ không phải là nghiệm của đa thức $N(x)$.'''
                    % (a, b_coef, k, k))
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Tại $x = %s$, đa thức $N(x)$ nhận giá trị bằng $0$' % fmt_frac(nghiem_duong)
    vd_da_1_s = 'Tại $x = %s$, đa thức $N(x)$ nhận giá trị bằng $%s$' % (fmt_frac(nghiem_duong), k)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Thay $x = %s$ vào đa thức $N(x)$, ta được:\\\\
    $N\\left(%s\\right) = %s \\cdot \\left(%s\\right)^2 + %s \\cdot %s - %s = %s + %s - %s = 0$.'''
                    % (fmt_frac(nghiem_duong), fmt_frac(nghiem_duong), a, fmt_frac(nghiem_duong),
                       b_coef, fmt_frac(nghiem_duong), k,
                       fmt_frac(Fraction(1, a)), fmt_frac(Fraction(b_coef, a)), k))
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Đa thức $N(x)$ có hai nghiệm là $x = -%s$ và $x = %s$' % (k, fmt_frac(nghiem_duong))
    vdc_da_1_s = 'Đa thức $N(x)$ chỉ có một nghiệm duy nhất là $x = -%s$' % k
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Từ kết quả ý a) và ý c), ta thấy cả hai giá trị $x = -%s$ và $x = %s$ đều làm cho đa thức $N(x)$ nhận giá trị bằng $0$ nên $N(x)$ có hai nghiệm là $x = -%s$ và $x = %s$.'''
                     % (k, fmt_frac(nghiem_duong), k, fmt_frac(nghiem_duong)))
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
