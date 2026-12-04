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
def bt_dang11_p2_b2_c1_ds7(self):
    # Dạng 11: Tìm số hữu tỉ x (dạng cộng trừ và quy tắc dấu ngoặc/chuyển vế)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        mau = random.choice([4, 5])
        a_tu = random.choice([i for i in range(1, mau) if math.gcd(i, mau) == 1])
        b_tu = random.choice([i for i in range(1, mau) if math.gcd(i, mau) == 1])
        c_ng = random.randint(1, 3)
        c_tu = random.choice([i for i in range(1, mau) if math.gcd(i, mau) == 1])

        fr_a = Fraction(a_tu, mau)
        fr_b = Fraction(b_tu, mau)
        fr_c = Fraction(-(c_ng * mau + c_tu), mau)

        val_xb = fr_a - fr_c
        val_x = val_xb - fr_b

        s_a = _fmt_frac(fr_a)
        s_b = _fmt_dec(fr_b)
        s_c = '-%s\\frac{%s}{%s}' % (c_ng, c_tu, mau)
        s_xb = _fmt_frac(val_xb)
        s_x = _fmt_dec(val_x)

        noidungcauhoi = ('''Tìm số hữu tỉ $x$ thỏa mãn đẳng thức: $%s - (x + %s) = %s$.''' % (s_a, s_b, s_c))

        m1_d = '\\True Áp dụng quy tắc tìm số trừ, ta được $x + %s = %s - \\left(%s\\right)$' % (s_b, s_a, s_c)
        m1_s = 'Áp dụng quy tắc tìm số trừ, ta được $x + %s = %s + \\left(%s\\right)$' % (s_b, s_a, s_c)
        lg_m1_d = '''Trong phép trừ $%s - (x + %s) = %s$, số trừ là $(x + %s)$ nên $x + %s = %s - \\left(%s\\right)$. Do đó mệnh đề đúng.''' % (s_a, s_b, s_c, s_b, s_b, s_a, s_c)
        lg_m1_s = '''Muốn tìm số trừ $(x + %s)$, ta lấy số bị trừ $%s$ trừ đi hiệu $%s$, tức là $x + %s = %s - \\left(%s\\right)$. Do đó mệnh đề sai.''' % (s_b, s_a, s_c, s_b, s_a, s_c)

        m2_d = '\\True Giá trị của biểu thức $x + %s$ bằng $%s$' % (s_b, s_xb)
        m2_s = 'Giá trị của biểu thức $x + %s$ bằng $%s$' % (s_b, _fmt_frac(fr_a + fr_c))
        lg_m2_d = '''Ta có $x + %s = %s - \\left(%s\\right) = %s + %s = %s$. Do đó mệnh đề đúng.''' % (s_b, s_a, s_c, s_a, _fmt_frac(-fr_c), s_xb)
        lg_m2_s = '''Ta có $x + %s = %s - \\left(%s\\right) = %s \\neq %s$. Do đó mệnh đề sai.''' % (s_b, s_a, s_c, s_xb, _fmt_frac(fr_a + fr_c))

        m3_d = '\\True Giá trị của $x$ tìm được là $%s$' % s_x
        m3_s = 'Giá trị của $x$ tìm được là $%s$' % _fmt_dec(val_x + 1)
        lg_m3_d = '''Ta có $x = %s - %s = %s - %s = %s$. Do đó mệnh đề đúng.''' % (s_xb, s_b, _fmt_dec(val_xb), s_b, s_x)
        lg_m3_s = '''Ta có $x = %s - %s = %s \\neq %s$. Do đó mệnh đề sai.''' % (s_xb, s_b, s_x, _fmt_dec(val_x + 1))

        if val_x.denominator == 1 and val_x > 0:
            m4_d = '\\True Giá trị của $x$ là một số nguyên dương'
            m4_s = 'Giá trị của $x$ là một số hữu tỉ âm'
            lg_m4_d = '''Vì $x = %s > 0$ và là số nguyên nên $x$ là một số nguyên dương. Do đó mệnh đề đúng.''' % s_x
            lg_m4_s = '''Vì $x = %s > 0$ nên $x$ là số hữu tỉ dương. Do đó mệnh đề sai.''' % s_x
        else:
            m4_d = '\\True Giá trị của $x$ là một số hữu tỉ dương'
            m4_s = 'Giá trị của $x$ là một số nguyên âm'
            lg_m4_d = '''Vì $x = %s > 0$ nên $x$ là một số hữu tỉ dương. Do đó mệnh đề đúng.''' % s_x
            lg_m4_s = '''Vì $x = %s > 0$ nên $x$ không phải là số nguyên âm. Do đó mệnh đề sai.''' % s_x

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
