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
def bt_dang3_p2_b2_c1_ds7(self):
    # Dạng 3: Quy tắc dấu ngoặc với phân số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m1 = random.choice([5, 6, 7])
        a1 = random.choice([i for i in range(1, m1) if math.gcd(i, m1) == 1])
        a2 = a1 + m1

        m2 = random.choice([4, 8, 9])
        b1 = random.choice([i for i in range(1, m2) if math.gcd(i, m2) == 1])
        b2 = m2 - b1
        c = random.randint(1, 4)

        val_A = -1 + 1 - c

        noidungcauhoi = ('''Cho biểu thức $A = \\frac{%s}{%s} - \\left(\\frac{%s}{%s} - \\frac{%s}{%s}\\right) + \\left(\\frac{%s}{%s} - %s\\right)$.''' % (a1, m1, a2, m1, b1, m2, b2, m2, c))

        m1_d = '\\True Khi bỏ dấu ngoặc, ta được $A = \\frac{%s}{%s} - \\frac{%s}{%s} + \\frac{%s}{%s} + \\frac{%s}{%s} - %s$' % (a1, m1, a2, m1, b1, m2, b2, m2, c)
        m1_s = 'Khi bỏ dấu ngoặc, ta được $A = \\frac{%s}{%s} - \\frac{%s}{%s} - \\frac{%s}{%s} + \\frac{%s}{%s} - %s$' % (a1, m1, a2, m1, b1, m2, b2, m2, c)
        lg_m1_d = '''Áp dụng quy tắc dấu ngoặc (đổi dấu các số hạng trong ngoặc có dấu "$-$" đằng trước và giữ nguyên dấu các số hạng trong ngoặc có dấu "$+$" đằng trước), ta được $A = \\frac{%s}{%s} - \\frac{%s}{%s} + \\frac{%s}{%s} + \\frac{%s}{%s} - %s$. Do đó mệnh đề đúng.''' % (a1, m1, a2, m1, b1, m2, b2, m2, c)
        lg_m1_s = '''Khi bỏ dấu ngoặc có dấu "$-$" đằng trước, ta phải đổi dấu $-\\frac{%s}{%s}$ thành $+\\frac{%s}{%s}$. Do đó mệnh đề sai.''' % (b1, m2, b1, m2)

        m2_d = '\\True Nhóm các phân số cùng mẫu, ta được $A = \\left(\\frac{%s}{%s} - \\frac{%s}{%s}\\right) + \\left(\\frac{%s}{%s} + \\frac{%s}{%s}\\right) - %s$' % (a1, m1, a2, m1, b1, m2, b2, m2, c)
        m2_s = 'Nhóm các phân số cùng mẫu, ta được $A = \\left(\\frac{%s}{%s} - \\frac{%s}{%s}\\right) - \\left(\\frac{%s}{%s} + \\frac{%s}{%s}\\right) - %s$' % (a1, m1, a2, m1, b1, m2, b2, m2, c)
        lg_m2_d = '''Áp dụng tính chất giao hoán và kết hợp, ta nhóm các phân số cùng mẫu thành $\\left(\\frac{%s}{%s} - \\frac{%s}{%s}\\right) + \\left(\\frac{%s}{%s} + \\frac{%s}{%s}\\right) - %s$. Do đó mệnh đề đúng.''' % (a1, m1, a2, m1, b1, m2, b2, m2, c)
        lg_m2_s = '''Hai phân số $\\frac{%s}{%s}$ và $\\frac{%s}{%s}$ đều mang dấu "$+$" nên khi đặt dấu ngoặc có dấu "$+$" đằng trước phải giữ nguyên dấu của chúng. Do đó mệnh đề sai.''' % (b1, m2, b2, m2)

        m3_d = '\\True Giá trị của biểu thức $A$ là $%s$' % val_A
        m3_s = 'Giá trị của biểu thức $A$ là $%s$' % (val_A + 2)
        lg_m3_d = '''Ta có $A = \\left(\\frac{%s}{%s} - \\frac{%s}{%s}\\right) + \\left(\\frac{%s}{%s} + \\frac{%s}{%s}\\right) - %s = (-1) + 1 - %s = %s$. Do đó mệnh đề đúng.''' % (a1, m1, a2, m1, b1, m2, b2, m2, c, c, val_A)
        lg_m3_s = '''Ta có $A = (-1) + 1 - %s = %s \\neq %s$. Do đó mệnh đề sai.''' % (c, val_A, val_A + 2)

        m4_d = '\\True Giá trị của biểu thức $A + %s$ bằng $0$' % c
        m4_s = 'Giá trị của biểu thức $A - %s$ bằng $0$' % c
        lg_m4_d = '''Vì $A = %s$ nên $A + %s = %s + %s = 0$. Do đó mệnh đề đúng.''' % (val_A, c, val_A, c)
        lg_m4_s = '''Vì $A = %s$ nên $A - %s = %s - %s = %s \\neq 0$. Do đó mệnh đề sai.''' % (val_A, c, val_A, c, val_A - c)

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
