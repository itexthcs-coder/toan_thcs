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
def bt_dang14_p2_b2_c1_ds7(self):
    # Dạng 14: Lập biểu thức từ bốn số hữu tỉ cho trước (kèm hình TikZ thẻ số)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([-2, -5])
        b = Fraction(1, 2)
        c = Fraction(-3, 4)
        d = 4

        bt1 = a * 2 - 3
        bt2 = Fraction(a - d, 1) * b / c

        tich4 = Fraction(a, 1) * b * c * d
        tong4 = Fraction(a, 1) + b + c + d

        sa = str(a)
        sb = _fmt_dec(b)
        sc = _fmt_frac(c)
        sd = str(d)

        tikz_cards = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) rectangle (1.4,0.9) node[pos=0.5] {$%s$};\n'
            '\\draw[line width=1pt] (2,0) rectangle (3.4,0.9) node[pos=0.5] {$%s$};\n'
            '\\draw[line width=1pt] (4,0) rectangle (5.4,0.9) node[pos=0.5] {$%s$};\n'
            '\\draw[line width=1pt] (6,0) rectangle (7.4,0.9) node[pos=0.5] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (sa, sb, sc, sd)

        noidungcauhoi = ('''Cho bốn tấm thẻ ghi bốn số hữu tỉ: $%s$; $%s$; $%s$; $%s$ như hình vẽ sau:\\
%s
Bạn An lập các biểu thức sử dụng cả bốn số trên (mỗi số một lần) cùng các phép toán $+, -, \\cdot, :$ và dấu ngoặc.''' % (sa, sb, sc, sd, tikz_cards))

        m1_d = '\\True Biểu thức $(%s) : %s + \\left(%s\\right) \\cdot %s$ có giá trị bằng $%s$' % (sa, sb, sc, sd, bt1)
        m1_s = 'Biểu thức $(%s) : %s + \\left(%s\\right) \\cdot %s$ có giá trị bằng $%s$' % (sa, sb, sc, sd, bt1 + 6)
        lg_m1_d = '''Ta có $(%s) : %s + \\left(%s\\right) \\cdot %s = (%s) + (-3) = %s$. Do đó mệnh đề đúng.''' % (sa, sb, sc, sd, a * 2, bt1)
        lg_m1_s = '''Ta có $(%s) : %s + \\left(%s\\right) \\cdot %s = (%s) + (-3) = %s \\neq %s$. Do đó mệnh đề sai.''' % (sa, sb, sc, sd, a * 2, bt1, bt1 + 6)

        m2_d = '\\True Biểu thức $[(%s) - %s] \\cdot %s : \\left(%s\\right)$ có giá trị bằng $%s$' % (sa, sd, sb, sc, _fmt_frac(bt2))
        m2_s = 'Biểu thức $[(%s) - %s] \\cdot %s : \\left(%s\\right)$ có giá trị bằng $%s$' % (sa, sd, sb, sc, _fmt_frac(-bt2))
        lg_m2_d = '''Ta có $[(%s) - %s] \\cdot %s : \\left(%s\\right) = (%s) \\cdot \\frac{1}{2} \\cdot \\left(-\\frac{4}{3}\\right) = %s$. Do đó mệnh đề đúng.''' % (sa, sd, sb, sc, a - d, _fmt_frac(bt2))
        lg_m2_s = '''Ta có $[(%s) - %s] \\cdot %s : \\left(%s\\right) = %s > 0$ (thương của hai số âm là số dương). Do đó mệnh đề sai.''' % (sa, sd, sb, sc, _fmt_frac(bt2))

        m3_d = '\\True Tích của cả bốn số hữu tỉ đã cho bằng $%s$' % _fmt_frac(tich4)
        m3_s = 'Tích của cả bốn số hữu tỉ đã cho bằng $%s$' % _fmt_frac(-tich4)
        lg_m3_d = '''Tích của bốn số là $(%s) \\cdot %s \\cdot \\left(%s\\right) \\cdot %s = %s$. Do đó mệnh đề đúng.''' % (sa, sb, sc, sd, _fmt_frac(tich4))
        lg_m3_s = '''Trong bốn số có hai số âm nên tích của bốn số là số dương: $%s \\neq %s$. Do đó mệnh đề sai.''' % (_fmt_frac(tich4), _fmt_frac(-tich4))

        m4_d = '\\True Tổng của cả bốn số hữu tỉ đã cho bằng $%s$' % _fmt_dec(tong4)
        m4_s = 'Tổng của cả bốn số hữu tỉ đã cho bằng $%s$' % _fmt_dec(tong4 + 1)
        lg_m4_d = '''Tổng của bốn số là $(%s) + %s + \\left(%s\\right) + %s = %s + 0,5 - 0,75 + 4 = %s$. Do đó mệnh đề đúng.''' % (sa, sb, sc, sd, sa, _fmt_dec(tong4))
        lg_m4_s = '''Tổng của bốn số là $%s + 0,5 - 0,75 + 4 = %s \\neq %s$. Do đó mệnh đề sai.''' % (sa, _fmt_dec(tong4), _fmt_dec(tong4 + 1))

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
