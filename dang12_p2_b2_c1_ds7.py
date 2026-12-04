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
def bt_dang12_p2_b2_c1_ds7(self):
    # Dạng 12: Tìm x dạng phối hợp các phép tính
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a_tu = random.choice([2, 3, 4])
        a_mau = a_tu + 1
        fr_a = Fraction(a_tu, a_mau)

        b_dec = random.choice([Fraction(3, 2), Fraction(5, 2), Fraction(7, 2)])

        vp_case = random.choice([
            (Fraction(-3, 4), Fraction(3, 8), -2),
            (Fraction(-3, 5), Fraction(3, 10), -2),
            (Fraction(-9, 10), Fraction(3, 10), -3)
        ])
        fr_c, fr_d, vp_val = vp_case
        ax_val = Fraction(vp_val, 1) - b_dec
        x_val = ax_val / fr_a

        lo_bound = math.floor(float(x_val))
        hi_bound = lo_bound + 1

        s_a = _fmt_frac(fr_a)
        s_b = _fmt_dec(b_dec)
        s_c = _fmt_dec(fr_c)
        s_d = _fmt_frac(fr_d)
        s_ax = _fmt_dec(ax_val)
        s_x = _fmt_dec(x_val)

        noidungcauhoi = ('''Cho đẳng thức: $%s x + %s = (%s) : %s$.''' % (s_a, s_b, s_c, s_d))

        m1_d = '\\True Vế phải của đẳng thức có giá trị bằng $%s$' % vp_val
        m1_s = 'Vế phải của đẳng thức có giá trị bằng $%s$' % (-vp_val)
        lg_m1_d = '''Ta có $(%s) : %s = %s \\cdot %s = %s$. Do đó mệnh đề đúng.''' % (s_c, s_d, _fmt_signed_frac(fr_c), _fmt_frac(Fraction(fr_d.denominator, fr_d.numerator)), vp_val)
        lg_m1_s = '''Ta có $(%s) : %s = %s < 0$ (thương của hai số trái dấu là số âm). Do đó mệnh đề sai.''' % (s_c, s_d, vp_val)

        m2_d = '\\True Từ đẳng thức đã cho, ta suy ra $%s x = %s$' % (s_a, s_ax)
        m2_s = 'Từ đẳng thức đã cho, ta suy ra $%s x = %s$' % (s_a, _fmt_dec(Fraction(vp_val, 1) + b_dec))
        lg_m2_d = '''Ta có $%s x + %s = %s \\Rightarrow %s x = %s - %s = %s$. Do đó mệnh đề đúng.''' % (s_a, s_b, vp_val, s_a, vp_val, s_b, s_ax)
        lg_m2_s = '''Chuyển vế $+ %s$ sang vế phải phải đổi dấu thành $- %s$: $%s x = %s - %s = %s$. Do đó mệnh đề sai.''' % (s_b, s_b, s_a, vp_val, s_b, s_ax)

        m3_d = '\\True Giá trị của $x$ tìm được là $%s$' % s_x
        m3_s = 'Giá trị của $x$ tìm được là $%s$' % _fmt_dec(ax_val * fr_a)
        lg_m3_d = '''Ta có $x = (%s) : %s = \\left(%s\\right) \\cdot %s = %s$. Do đó mệnh đề đúng.''' % (s_ax, s_a, _fmt_signed_frac(ax_val), _fmt_frac(Fraction(a_mau, a_tu)), s_x)
        lg_m3_s = '''Muốn tìm thừa số $x$, ta lấy tích $%s$ chia cho thừa số $%s$ chứ không nhân với $%s$. Do đó mệnh đề sai.''' % (s_ax, s_a, s_a)

        m4_d = '\\True Trên trục số, điểm biểu diễn $x$ nằm giữa hai số nguyên $%s$ và $%s$' % (lo_bound, hi_bound)
        m4_s = 'Trên trục số, điểm biểu diễn $x$ nằm giữa hai số nguyên $%s$ và $%s$' % (hi_bound, hi_bound + 1)
        lg_m4_d = '''Vì $%s < %s < %s$ nên trên trục số, điểm biểu diễn $x = %s$ nằm giữa hai số nguyên $%s$ và $%s$. Do đó mệnh đề đúng.''' % (lo_bound, s_x, hi_bound, s_x, lo_bound, hi_bound)
        lg_m4_s = '''Vì $%s < %s < %s$ nên điểm biểu diễn $x$ nằm giữa $%s$ và $%s$. Do đó mệnh đề sai.''' % (lo_bound, s_x, hi_bound, lo_bound, hi_bound)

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
