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
def bt_dang5_p2_b2_c1_ds7(self):
    # Dạng 5: Tính giá trị và biểu diễn số hữu tỉ trên trục số (kèm hình vẽ TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        case_type = random.choice([1, 2])
        if case_type == 1:
            val = Fraction(-1, 2)
            p_str = '\\frac{-3}{4} + 0,25'
            q_str = '\\left(-\\frac{2}{3}\\right) \\cdot 0,75'
            r_str = '-0,6 : \\frac{6}{5}'
            lg_pqr = '''Ta có: $P = \\frac{-3}{4} + \\frac{1}{4} = -\\frac{1}{2} = -0,5$; $Q = \\left(-\\frac{2}{3}\\right) \\cdot \\frac{3}{4} = -\\frac{1}{2} = -0,5$; $R = \\frac{-3}{5} \\cdot \\frac{5}{6} = -\\frac{1}{2} = -0,5$.'''
            tikz_code = (
                '\\begin{center}\n'
                '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
                '\\draw[->, line width=1pt] (-3,0) -- (3,0);\n'
                '\\draw[line width=1pt] (-2,-0.1) -- (-2,0.1) node[below=4pt] {$-1$};\n'
                '\\draw[line width=1pt] (0,-0.1) -- (0,0.1) node[below=4pt] {$0$};\n'
                '\\draw[line width=1pt] (2,-0.1) -- (2,0.1) node[below=4pt] {$1$};\n'
                '\\fill (-1,0) circle (1pt) node[above=4pt] {$-0,5$};\n'
                '\\end{tikzpicture}\n'
                '\\end{center}'
            )
        else:
            val = Fraction(-1, 4)
            p_str = '\\frac{-3}{4} + 0,5'
            q_str = '\\left(-\\frac{1}{3}\\right) \\cdot 0,75'
            r_str = '-0,3 : \\frac{6}{5}'
            lg_pqr = '''Ta có: $P = \\frac{-3}{4} + \\frac{2}{4} = -\\frac{1}{4} = -0,25$; $Q = \\left(-\\frac{1}{3}\\right) \\cdot \\frac{3}{4} = -\\frac{1}{4} = -0,25$; $R = \\frac{-3}{10} \\cdot \\frac{5}{6} = -\\frac{1}{4} = -0,25$.'''
            tikz_code = (
                '\\begin{center}\n'
                '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
                '\\draw[->, line width=1pt] (-4.5,0) -- (2.5,0);\n'
                '\\draw[line width=1pt] (-4,-0.1) -- (-4,0.1) node[below=4pt] {$-1$};\n'
                '\\draw[line width=1pt] (-3,-0.07) -- (-3,0.07);\n'
                '\\draw[line width=1pt] (-2,-0.07) -- (-2,0.07);\n'
                '\\draw[line width=1pt] (0,-0.1) -- (0,0.1) node[below=4pt] {$0$};\n'
                '\\fill (-1,0) circle (1pt) node[above=4pt] {$-0,25$};\n'
                '\\end{tikzpicture}\n'
                '\\end{center}'
            )

        s_val = _fmt_dec(val)
        s_sum = _fmt_dec(3 * val)

        noidungcauhoi = ('''Cho ba biểu thức: $P = %s$; $Q = %s$; $R = %s$.''' % (p_str, q_str, r_str))

        m1_d = '\\True Cả ba biểu thức $P, Q, R$ đều có giá trị bằng $%s$' % s_val
        m1_s = 'Cả ba biểu thức $P, Q, R$ đều có giá trị bằng $%s$' % _fmt_dec(-val)
        lg_m1_d = lg_pqr + ' Do đó mệnh đề đúng.'
        lg_m1_s = lg_pqr + ' Các giá trị đều là số âm nên mệnh đề sai.'

        m2_d = '\\True Trên trục số, điểm biểu diễn giá trị của $P$ nằm bên trái điểm $0$'
        m2_s = 'Trên trục số, điểm biểu diễn giá trị của $P$ nằm bên phải điểm $0$'
        lg_m2_d = '''Vì $P = %s < 0$ nên trên trục số nằm ngang, điểm biểu diễn giá trị của $P$ nằm bên trái điểm $0$.\\
%s\\
Do đó mệnh đề đúng.''' % (s_val, tikz_code)
        lg_m2_s = '''Vì $P = %s < 0$ nên trên trục số nằm ngang, điểm biểu diễn giá trị của $P$ nằm bên trái điểm $0$.\\
%s\\
Do đó mệnh đề sai.''' % (s_val, tikz_code)

        m3_d = '\\True Tổng $P + Q + R$ có giá trị bằng $%s$' % s_sum
        m3_s = 'Tổng $P + Q + R$ có giá trị bằng $%s$' % _fmt_dec(-3 * val)
        lg_m3_d = '''Ta có $P + Q + R = (%s) + (%s) + (%s) = %s$. Do đó mệnh đề đúng.''' % (s_val, s_val, s_val, s_sum)
        lg_m3_s = '''Ta có $P + Q + R = (%s) + (%s) + (%s) = %s \\neq %s$. Do đó mệnh đề sai.''' % (s_val, s_val, s_val, s_sum, _fmt_dec(-3 * val))

        m4_d = '\\True Biểu thức $P - Q + R$ có giá trị bằng $%s$' % s_val
        m4_s = 'Biểu thức $P - Q + R$ có giá trị bằng $0$'
        lg_m4_d = '''Ta có $P - Q + R = (%s) - (%s) + (%s) = 0 + (%s) = %s$. Do đó mệnh đề đúng.''' % (s_val, s_val, s_val, s_val, s_val)
        lg_m4_s = '''Ta có $P - Q + R = (%s) - (%s) + (%s) = %s \\neq 0$. Do đó mệnh đề sai.''' % (s_val, s_val, s_val, s_val)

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
