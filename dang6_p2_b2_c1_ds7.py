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
def bt_dang6_p2_b2_c1_ds7(self):
    # Dạng 6: Tính chất phân phối của phép nhân đối với phép cộng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            mau = random.choice([7, 9, 11])
            tu = random.choice([i for i in range(2, mau) if math.gcd(i, mau) == 1])
            k_int = random.choice([i for i in range(3, 7) if i % mau != 0])
            a_nguyen = random.randint(1, k_int - 2)
            a_dec_part = random.choice([1, 2, 3, 4])
            fr_a = Fraction(a_nguyen * 5 + a_dec_part, 5)
            fr_b = Fraction(k_int, 1) - fr_a
            if fr_b > 0 and fr_b.denominator == 5:
                break

        fr_k = Fraction(tu, mau)
        val_C = fr_k * (-Fraction(k_int, 1))
        str_mix = '-%s\\frac{%s}{5}' % (a_nguyen, a_dec_part)
        str_a_dec = _fmt_dec(-fr_a)
        str_b_dec = _fmt_dec(-fr_b)
        str_C = _fmt_frac(val_C)

        noidungcauhoi = ('''Cho biểu thức $C = \\frac{%s}{%s} \\cdot \\left(%s\\right) + \\frac{%s}{%s} \\cdot (%s)$.''' % (tu, mau, str_mix, tu, mau, str_b_dec))

        m1_d = '\\True Viết dưới dạng số thập phân, ta có $%s = %s$' % (str_mix, str_a_dec)
        m1_s = 'Viết dưới dạng số thập phân, ta có $%s = %s$' % (str_mix, _fmt_dec(-(a_nguyen + Fraction(a_dec_part, 10))))
        lg_m1_d = '''Ta có $%s = -\\left(%s + \\frac{%s}{5}\\right) = -(%s + %s) = %s$. Do đó mệnh đề đúng.''' % (str_mix, a_nguyen, a_dec_part, a_nguyen, _fmt_dec(Fraction(a_dec_part, 5)), str_a_dec)
        lg_m1_s = '''Ta có $\\frac{%s}{5} = %s$ nên $%s = %s \\neq %s$. Do đó mệnh đề sai.''' % (a_dec_part, _fmt_dec(Fraction(a_dec_part, 5)), str_mix, str_a_dec, _fmt_dec(-(a_nguyen + Fraction(a_dec_part, 10))))

        m2_d = '\\True Áp dụng tính chất phân phối, ta được $C = \\frac{%s}{%s} \\cdot (%s %s)$' % (tu, mau, str_a_dec, str_b_dec)
        m2_s = 'Áp dụng tính chất phân phối, ta được $C = \\frac{%s}{%s} \\cdot (%s + %s)$' % (tu, mau, str_a_dec, _fmt_dec(fr_b))
        lg_m2_d = '''Áp dụng tính chất phân phối của phép nhân đối với phép cộng $a \\cdot b + a \\cdot c = a \\cdot (b + c)$, ta có $C = \\frac{%s}{%s} \\cdot [%s + (%s)] = \\frac{%s}{%s} \\cdot (%s %s)$. Do đó mệnh đề đúng.''' % (tu, mau, str_a_dec, str_b_dec, tu, mau, str_a_dec, str_b_dec)
        lg_m2_s = '''Số hạng thứ hai nhân với $%s$ (mang dấu âm) chứ không phải $+%s$. Do đó mệnh đề sai.''' % (str_b_dec, _fmt_dec(fr_b))

        m3_d = '\\True Giá trị rút gọn của biểu thức $C$ là $%s$' % str_C
        m3_s = 'Giá trị rút gọn của biểu thức $C$ là $%s$' % _fmt_frac(-val_C)
        lg_m3_d = '''Ta có $C = \\frac{%s}{%s} \\cdot (-%s) = %s$. Do đó mệnh đề đúng.''' % (tu, mau, k_int, str_C)
        lg_m3_s = '''Ta có $C = \\frac{%s}{%s} \\cdot (-%s) = %s < 0$. Do đó mệnh đề sai.''' % (tu, mau, k_int, str_C)

        m4_d = '\\True Kết quả của $C$ là một phân số tối giản có tử số bằng $-%s$' % (tu * k_int)
        m4_s = 'Kết quả của $C$ là một số nguyên âm'
        lg_m4_d = '''Vì $\\gcd(%s, %s) = 1$ nên $C = %s$ là phân số tối giản có tử số bằng $-%s$. Do đó mệnh đề đúng.''' % (tu * k_int, mau, str_C, tu * k_int)
        lg_m4_s = '''Vì $-%s$ không chia hết cho $%s$ nên $C = %s$ không phải là số nguyên. Do đó mệnh đề sai.''' % (tu * k_int, mau, str_C)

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
