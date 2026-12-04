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
def bt_dang10_p2_b2_c1_ds7(self):
    # Dạng 10: Rút gọn biểu thức phân số tầng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([2, 3])
        m1, m2 = 3, 5
        t1 = random.choice([1, 2])
        t2 = random.choice([1, 2, 3])
        k = random.choice([2, 3])

        tu_val = Fraction(a, 1) - Fraction(t1, m1) + Fraction(t2, m2)
        s_tu = _fmt_frac(tu_val)
        inv_k = Fraction(1, k)
        s_inv_k = _fmt_frac(inv_k)

        noidungcauhoi = ('''Cho biểu thức $G = \\frac{%s - \\frac{%s}{%s} + \\frac{%s}{%s}}{%s - \\frac{%s}{%s} + \\frac{%s}{%s}} - \\frac{1}{%s}$.''' % (a, t1, m1, t2, m2, k * a, k * t1, m1, k * t2, m2, k))

        m1_d = '\\True Tử số của phân thức thứ nhất có giá trị bằng $%s$' % s_tu
        m1_s = 'Tử số của phân thức thứ nhất có giá trị bằng $\\frac{%s}{15}$' % (tu_val.numerator + 2)
        lg_m1_d = '''Ta có $%s - \\frac{%s}{%s} + \\frac{%s}{%s} = \\frac{%s - %s + %s}{15} = %s$. Do đó mệnh đề đúng.''' % (a, t1, m1, t2, m2, a * 15, t1 * 5, t2 * 3, s_tu)
        lg_m1_s = '''Ta có $%s - \\frac{%s}{%s} + \\frac{%s}{%s} = \\frac{%s - %s + %s}{15} = %s \\neq \\frac{%s}{15}$. Do đó mệnh đề sai.''' % (a, t1, m1, t2, m2, a * 15, t1 * 5, t2 * 3, s_tu, tu_val.numerator + 2)

        m2_d = '\\True Mẫu số của phân thức thứ nhất gấp $%s$ lần tử số của nó' % k
        m2_s = 'Tử số của phân thức thứ nhất gấp $%s$ lần mẫu số của nó' % k
        lg_m2_d = '''Ta có mẫu số là $%s - \\frac{%s}{%s} + \\frac{%s}{%s} = %s\\left(%s - \\frac{%s}{%s} + \\frac{%s}{%s}\\right)$, gấp $%s$ lần tử số. Do đó mệnh đề đúng.''' % (k * a, k * t1, m1, k * t2, m2, k, a, t1, m1, t2, m2, k)
        lg_m2_s = '''Mẫu số gấp $%s$ lần tử số chứ không phải tử số gấp $%s$ lần mẫu số. Do đó mệnh đề sai.''' % (k, k)

        m3_d = '\\True Phân thức thứ nhất rút gọn được kết quả là $%s$' % s_inv_k
        m3_s = 'Phân thức thứ nhất rút gọn được kết quả là $%s$' % k
        lg_m3_d = '''Ta có $\\frac{%s - \\frac{%s}{%s} + \\frac{%s}{%s}}{%s\\left(%s - \\frac{%s}{%s} + \\frac{%s}{%s}\\right)} = %s$. Do đó mệnh đề đúng.''' % (a, t1, m1, t2, m2, k, a, t1, m1, t2, m2, s_inv_k)
        lg_m3_s = '''Vì mẫu gấp $%s$ lần tử nên phân thức rút gọn được $%s \\neq %s$. Do đó mệnh đề sai.''' % (k, s_inv_k, k)

        m4_d = '\\True Giá trị của biểu thức $G$ bằng $0$'
        m4_s = 'Giá trị của biểu thức $G$ bằng $%s$' % s_inv_k
        lg_m4_d = '''Ta có $G = %s - %s = 0$. Do đó mệnh đề đúng.''' % (s_inv_k, s_inv_k)
        lg_m4_s = '''Ta có $G = %s - %s = 0 \\neq %s$. Do đó mệnh đề sai.''' % (s_inv_k, s_inv_k, s_inv_k)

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
