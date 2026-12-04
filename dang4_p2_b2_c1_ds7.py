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
def bt_dang4_p2_b2_c1_ds7(self):
    # Dạng 4: Quy tắc dấu ngoặc nhiều tầng với số thập phân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a_int = random.randint(11, 18)
        b_int = random.randint(3, 6)
        c_int = random.randint(2, 5)
        d_int = random.randint(1, 3)
        dec1 = random.choice([25, 35, 45, 75])
        dec2 = random.choice([15, 25, 35, 65])
        a = Fraction(a_int * 100 + dec1, 100)
        b = Fraction(b_int * 100 + dec1, 100)
        c = Fraction(c_int * 100 + dec2, 100)
        d = Fraction(d_int * 100 + dec2, 100)

        val_B = a - b + c - d
        bu_nguyen = math.ceil(float(val_B))
        phan_bu = Fraction(bu_nguyen, 1) - val_B

        sa, sb, sc, sd = _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(d)
        sB = _fmt_dec(val_B)

        noidungcauhoi = ('''Xét biểu thức $B = %s - [%s - (%s - %s)]$.''' % (sa, sb, sc, sd))

        m1_d = '\\True Bỏ dấu ngoặc tròn trước, ta được $B = %s - [%s - %s + %s]$' % (sa, sb, sc, sd)
        m1_s = 'Bỏ dấu ngoặc tròn trước, ta được $B = %s - [%s - %s - %s]$' % (sa, sb, sc, sd)
        lg_m1_d = '''Vì trước dấu ngoặc tròn $(%s - %s)$ có dấu "$-$" nên khi bỏ ngoặc ta đổi dấu thành $- %s + %s$. Do đó mệnh đề đúng.''' % (sc, sd, sc, sd)
        lg_m1_s = '''Khi bỏ dấu ngoặc tròn có dấu "$-$" đằng trước, ta phải đổi dấu $- %s$ thành $+ %s$. Do đó mệnh đề sai.''' % (sd, sd)

        m2_d = '\\True Bỏ toàn bộ dấu ngoặc, ta được $B = %s - %s + %s - %s$' % (sa, sb, sc, sd)
        m2_s = 'Bỏ toàn bộ dấu ngoặc, ta được $B = %s - %s - %s + %s$' % (sa, sb, sc, sd)
        lg_m2_d = '''Từ $B = %s - [%s - %s + %s]$, bỏ dấu ngoặc vuông có dấu "$-$" đằng trước ta đổi dấu tất cả các số hạng bên trong: $B = %s - %s + %s - %s$. Do đó mệnh đề đúng.''' % (sa, sb, sc, sd, sa, sb, sc, sd)
        lg_m2_s = '''Khi bỏ dấu ngoặc vuông có dấu "$-$" đằng trước, các số hạng bên trong ngoặc vuông đều phải đổi dấu thành $B = %s - %s + %s - %s$. Do đó mệnh đề sai.''' % (sa, sb, sc, sd)

        m3_d = '\\True Giá trị của biểu thức $B$ bằng $%s$' % sB
        m3_s = 'Giá trị của biểu thức $B$ bằng $%s$' % _fmt_dec(val_B - 1)
        lg_m3_d = '''Ta có $B = (%s - %s) + (%s - %s) = %s + %s = %s$. Do đó mệnh đề đúng.''' % (sa, sb, sc, sd, _fmt_dec(a - b), _fmt_dec(c - d), sB)
        lg_m3_s = '''Ta có $B = (%s - %s) + (%s - %s) = %s \\neq %s$. Do đó mệnh đề sai.''' % (sa, sb, sc, sd, sB, _fmt_dec(val_B - 1))

        m4_d = '\\True Nếu cộng thêm $%s$ vào $B$ thì ta được số tự nhiên $%s$' % (_fmt_dec(phan_bu), bu_nguyen)
        m4_s = 'Nếu cộng thêm $%s$ vào $B$ thì ta được số tự nhiên $%s$' % (_fmt_dec(phan_bu), bu_nguyen + 1)
        lg_m4_d = '''Ta có $B + %s = %s + %s = %s$ là một số tự nhiên. Do đó mệnh đề đúng.''' % (_fmt_dec(phan_bu), sB, _fmt_dec(phan_bu), bu_nguyen)
        lg_m4_s = '''Ta có $B + %s = %s + %s = %s \\neq %s$. Do đó mệnh đề sai.''' % (_fmt_dec(phan_bu), sB, _fmt_dec(phan_bu), bu_nguyen, bu_nguyen + 1)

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
