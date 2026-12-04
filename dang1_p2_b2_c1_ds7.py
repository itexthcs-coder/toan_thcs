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
def bt_dang1_p2_b2_c1_ds7(self):
    # Dạng 1: Đổi dạng và cộng, trừ hai số hữu tỉ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            mau = random.choice([4, 5, 8])
            tu1 = random.choice([i for i in range(-15, -2) if i % mau != 0 and math.gcd(abs(i), mau) == 1])
            phan_nguyen2 = random.randint(1, 3)
            tu_le2 = random.choice([i for i in range(1, mau) if math.gcd(i, mau) == 1])
            tu2 = phan_nguyen2 * mau + tu_le2
            if tu1 + tu2 != 0 and abs(tu1 + tu2) % mau != 0:
                break

        fr_x = Fraction(tu1, mau)
        fr_y = Fraction(tu2, mau)
        x_dec_str = _fmt_dec(fr_x)
        y_mix_str = '%s\\frac{%s}{%s}' % (phan_nguyen2, tu_le2, mau)

        x_frac_str = _fmt_signed_frac(fr_x)
        y_frac_str = _fmt_signed_frac(fr_y)

        tong = fr_x + fr_y
        tong_str = _fmt_frac(tong)
        tong_sai_int = str(random.choice([1, 2, 3]))

        hieu = fr_x - fr_y
        hieu_str = _fmt_frac(hieu)
        hieu_sai = _fmt_frac(fr_y - fr_x)

        so_doi_x = -fr_x
        chenh_lech = fr_y - so_doi_x
        chenh_str = _fmt_dec(chenh_lech)

        noidungcauhoi = ('''Cho hai số hữu tỉ $x = %s$ và $y = %s$.''' % (x_dec_str, y_mix_str))

        m1_d = '\\True Viết dưới dạng phân số với mẫu dương, ta có $x = %s$ và $y = %s$' % (x_frac_str, y_frac_str)
        m1_s = 'Viết dưới dạng phân số với mẫu dương, ta có $x = %s$ và $y = %s$' % (_fmt_signed_frac(-fr_x), y_frac_str)
        list_m1 = [m1_d, m1_s]
        lg_m1_d = '''Ta có $x = %s = %s$ và $y = %s = \\frac{%s \\cdot %s + %s}{%s} = %s$. Do đó mệnh đề đúng.''' % (x_dec_str, x_frac_str, y_mix_str, phan_nguyen2, mau, tu_le2, mau, y_frac_str)
        lg_m1_s = '''Ta có $x = %s = %s$ (mang dấu âm) và $y = %s = %s$. Do đó mệnh đề sai.''' % (x_dec_str, x_frac_str, y_mix_str, y_frac_str)

        m2_d = '\\True Tổng $x + y$ có giá trị bằng $%s$' % tong_str
        m2_s = 'Tổng $x + y$ là một số nguyên dương bằng $%s$' % tong_sai_int
        list_m2 = [m2_d, m2_s]
        lg_m2_d = '''Ta có $x + y = %s + %s = \\frac{%s + %s}{%s} = %s$. Do đó mệnh đề đúng.''' % (x_frac_str, y_frac_str, tu1, tu2, mau, tong_str)
        lg_m2_s = '''Ta có $x + y = %s + %s = %s$ (không phải là số nguyên). Do đó mệnh đề sai.''' % (x_frac_str, y_frac_str, tong_str)

        m3_d = '\\True Hiệu $x - y$ bằng $%s$' % hieu_str
        m3_s = 'Hiệu $x - y$ bằng $%s$' % hieu_sai
        list_m3 = [m3_d, m3_s]
        lg_m3_d = '''Ta có $x - y = %s - %s = \\frac{%s - %s}{%s} = %s$. Do đó mệnh đề đúng.''' % (x_frac_str, y_frac_str, tu1, tu2, mau, hieu_str)
        lg_m3_s = '''Ta có $x - y = %s - %s = %s \\neq %s$. Do đó mệnh đề sai.''' % (x_frac_str, y_frac_str, hieu_str, hieu_sai)

        m4_d = '\\True Số đối của $x$ nhỏ hơn $y$ một khoảng bằng $%s$' % chenh_str
        m4_s = 'Số đối của $x$ lớn hơn $y$ một khoảng bằng $%s$' % chenh_str
        list_m4 = [m4_d, m4_s]
        lg_m4_d = '''Số đối của $x$ là $-x = %s$. Ta có $y - (-x) = %s - %s = %s > 0$, nên số đối của $x$ nhỏ hơn $y$ là $%s$. Do đó mệnh đề đúng.''' % (_fmt_dec(so_doi_x), _fmt_dec(fr_y), _fmt_dec(so_doi_x), chenh_str, chenh_str)
        lg_m4_s = '''Số đối của $x$ là $-x = %s < %s = y$, nên số đối của $x$ nhỏ hơn $y$. Do đó mệnh đề sai.''' % (_fmt_dec(so_doi_x), _fmt_dec(fr_y))

        while True:
            idx1 = random.choice([0, 1])
            idx2 = random.choice([0, 1])
            idx3 = random.choice([0, 1])
            idx4 = random.choice([0, 1])
            ans_list = [list_m1[idx1], list_m2[idx2], list_m3[idx3], list_m4[idx4]]
            sol_list = [
                lg_m1_d if idx1 == 0 else lg_m1_s,
                lg_m2_d if idx2 == 0 else lg_m2_s,
                lg_m3_d if idx3 == 0 else lg_m3_s,
                lg_m4_d if idx4 == 0 else lg_m4_s
            ]
            t_cnt = sum('\\True' in a for a in ans_list)
            if 1 <= t_cnt <= 3:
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
