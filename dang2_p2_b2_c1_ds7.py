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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        f_val = float(val)
        if round(f_val, 6) == f_val:
            s = ('%g' % f_val).replace('.', ',')
            return s
        return '\\frac{%s}{%s}' % (val.numerator, val.denominator)
    s = ('%g' % val) if isinstance(val, float) else str(val)
    return s.replace('.', ',')

def _fmt_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    if fr.numerator < 0:
        return '-\\frac{%s}{%s}' % (abs(fr.numerator), fr.denominator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

def _fmt_signed_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)
def bt_dang2_p2_b2_c1_ds7(self):
    # Dạng 2: Phép nhân và phép chia hai số hữu tỉ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            b_den = random.choice([4, 5])
            b_num = random.choice([1, 2, 3, 4])
            if math.gcd(b_num, b_den) != 1:
                continue
            k_m = random.choice([2, 3, 4, 5])
            a_num = k_m * b_num
            a_den = b_den
            if a_num % a_den == 0:
                continue
            c_den = random.choice([4, 5, 10])
            c_num = random.choice([3, 7, 9, 11])
            if math.gcd(c_num, c_den) != 1:
                continue
            d_num = c_den
            d_den = random.choice([2, 3])
            if c_num % d_den == 0:
                continue
            break

        fr_a = Fraction(-a_num, a_den)
        fr_b = Fraction(b_num, b_den)
        fr_c = Fraction(-c_num, c_den)
        fr_d = Fraction(d_num, d_den)

        ph_nguyen = a_num // a_den
        ph_tu = a_num % a_den
        str_a = '-%s\\frac{%s}{%s}' % (ph_nguyen, ph_tu, a_den)
        str_b = _fmt_dec(fr_b)
        str_c = _fmt_dec(fr_c)
        str_d = _fmt_frac(fr_d)

        val_M = fr_a / fr_b
        val_N = fr_c * fr_d
        tich_MN = val_M * val_N
        thuong_MN = val_M / val_N

        noidungcauhoi = ('''Cho hai biểu thức $M = \\left(%s\\right) : %s$ và $N = (%s) \\cdot %s$.''' % (str_a, str_b, str_c, str_d))

        m1_d = '\\True Giá trị của biểu thức $M$ là $%s$' % _fmt_frac(val_M)
        m1_s = 'Giá trị của biểu thức $M$ là $%s$' % _fmt_frac(-val_M)
        lg_m1_d = '''Ta có $M = \\left(%s\\right) : %s = %s : %s = %s \\cdot %s = %s$. Do đó mệnh đề đúng.''' % (str_a, str_b, _fmt_signed_frac(fr_a), _fmt_signed_frac(fr_b), _fmt_signed_frac(fr_a), _fmt_signed_frac(Fraction(b_den, b_num)), _fmt_frac(val_M))
        lg_m1_s = '''Ta có $M = %s : %s = %s < 0$ (thương của hai số trái dấu là số âm). Do đó mệnh đề sai.''' % (_fmt_signed_frac(fr_a), _fmt_signed_frac(fr_b), _fmt_frac(val_M))

        m2_d = '\\True Giá trị của biểu thức $N$ là $%s$' % _fmt_frac(val_N)
        m2_s = 'Giá trị của biểu thức $N$ là $%s$' % _fmt_frac(-val_N)
        lg_m2_d = '''Ta có $N = (%s) \\cdot %s = %s \\cdot %s = %s$. Do đó mệnh đề đúng.''' % (str_c, str_d, _fmt_signed_frac(fr_c), str_d, _fmt_frac(val_N))
        lg_m2_s = '''Ta có $N = %s \\cdot %s = %s < 0$ (tích của hai số trái dấu là số âm). Do đó mệnh đề sai.''' % (_fmt_signed_frac(fr_c), str_d, _fmt_frac(val_N))

        m3_d = '\\True Tích $M \\cdot N$ là một số hữu tỉ dương bằng $%s$' % _fmt_frac(tich_MN)
        m3_s = 'Tích $M \\cdot N$ là một số hữu tỉ âm bằng $%s$' % _fmt_frac(-tich_MN)
        lg_m3_d = '''Ta có $M \\cdot N = (%s) \\cdot \\left(%s\\right) = %s > 0$. Do đó mệnh đề đúng.''' % (_fmt_frac(val_M), _fmt_frac(val_N), _fmt_frac(tich_MN))
        lg_m3_s = '''Vì $M < 0$ và $N < 0$ nên tích $M \\cdot N = (%s) \\cdot \\left(%s\\right) = %s > 0$. Do đó mệnh đề sai.''' % (_fmt_frac(val_M), _fmt_frac(val_N), _fmt_frac(tich_MN))

        m4_d = '\\True Thương $M : N$ có giá trị bằng $%s$' % _fmt_frac(thuong_MN)
        m4_s = 'Thương $M : N$ có giá trị bằng $%s$' % _fmt_frac(thuong_MN + 1)
        lg_m4_d = '''Ta có $M : N = (%s) : \\left(%s\\right) = (%s) \\cdot \\left(%s\\right) = %s$. Do đó mệnh đề đúng.''' % (_fmt_frac(val_M), _fmt_frac(val_N), _fmt_frac(val_M), _fmt_frac(Fraction(val_N.denominator, val_N.numerator)), _fmt_frac(thuong_MN))
        lg_m4_s = '''Ta có $M : N = (%s) : \\left(%s\\right) = %s \\neq %s$. Do đó mệnh đề sai.''' % (_fmt_frac(val_M), _fmt_frac(val_N), _fmt_frac(thuong_MN), _fmt_frac(thuong_MN + 1))

        list_m1, list_m2, list_m3, list_m4 = [m1_d, m1_s], [m2_d, m2_s], [m3_d, m3_s], [m4_d, m4_s]
        while True:
            i1, i2, i3, i4 = random.choice([0,1]), random.choice([0,1]), random.choice([0,1]), random.choice([0,1])
            ans_list = [list_m1[i1], list_m2[i2], list_m3[i3], list_m4[i4]]
            sol_list = [lg_m1_d if i1==0 else lg_m1_s, lg_m2_d if i2==0 else lg_m2_s, lg_m3_d if i3==0 else lg_m3_s, lg_m4_d if i4==0 else lg_m4_s]
            if 1 <= sum('\\True' in a for a in ans_list) <= 3:
                break
        combined = list(zip(ans_list, sol_list))
        random.shuffle(combined)
        sh_ans, sh_sol = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sh_ans[0]) + '}\n'
               '{' + str(sh_ans[1]) + '}\n'
               '{' + str(sh_ans[2]) + '}\n'
               '{' + str(sh_ans[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(sh_sol[0]) + '\n'
               '\\item ' + str(sh_sol[1]) + '\n'
               '\\item ' + str(sh_sol[2]) + '\n'
               '\\item ' + str(sh_sol[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
