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
def bt_dang13_p2_b2_c1_ds7(self):
    # Dạng 13: Tính tổng dãy phân số viết theo quy luật
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n_end = random.choice([17, 19, 21, 23])
        m_last = n_end + 2
        s_num = (m_last - 1) // 2
        s_den = m_last
        val_S = Fraction(s_num, s_den)
        s_S = _fmt_frac(val_S)

        noidungcauhoi = ('''Cho tổng $S = \\frac{1}{1 \\cdot 3} + \\frac{1}{3 \\cdot 5} + \\frac{1}{5 \\cdot 7} + \\dots + \\frac{1}{%s \\cdot %s}$.''' % (n_end, m_last))

        m1_d = '\\True Với mọi số tự nhiên $n \\ge 1$, ta có $\\frac{1}{n(n+2)} = \\frac{1}{2}\\left(\\frac{1}{n} - \\frac{1}{n+2}\\right)$'
        m1_s = 'Với mọi số tự nhiên $n \\ge 1$, ta có $\\frac{1}{n(n+2)} = \\frac{1}{n} - \\frac{1}{n+2}$'
        lg_m1_d = '''Ta có $\\frac{1}{n} - \\frac{1}{n+2} = \\frac{(n+2) - n}{n(n+2)} = \\frac{2}{n(n+2)}$, suy ra $\\frac{1}{n(n+2)} = \\frac{1}{2}\\left(\\frac{1}{n} - \\frac{1}{n+2}\\right)$. Do đó mệnh đề đúng.'''
        lg_m1_s = '''Ta có $\\frac{1}{n} - \\frac{1}{n+2} = \\frac{2}{n(n+2)} \\neq \\frac{1}{n(n+2)}$. Do đó mệnh đề sai.'''

        m2_d = '\\True Nhân cả hai vế của $S$ với $2$, ta được $2S = \\left(1 - \\frac{1}{3}\\right) + \\left(\\frac{1}{3} - \\frac{1}{5}\\right) + \\dots + \\left(\\frac{1}{%s} - \\frac{1}{%s}\\right)$' % (n_end, m_last)
        m2_s = 'Nhân cả hai vế của $S$ với $2$, ta được $2S = 1 + \\frac{1}{%s}$' % m_last
        lg_m2_d = '''Ta có $2S = \\frac{2}{1 \\cdot 3} + \\frac{2}{3 \\cdot 5} + \\dots + \\frac{2}{%s \\cdot %s} = \\left(1 - \\frac{1}{3}\\right) + \\left(\\frac{1}{3} - \\frac{1}{5}\\right) + \\dots + \\left(\\frac{1}{%s} - \\frac{1}{%s}\\right)$. Do đó mệnh đề đúng.''' % (n_end, m_last, n_end, m_last)
        lg_m2_s = '''Sau khi triệt tiêu các phân số đối nhau ở giữa, ta được $2S = 1 - \\frac{1}{%s}$ chứ không phải $1 + \\frac{1}{%s}$. Do đó mệnh đề sai.''' % (m_last, m_last)

        m3_d = '\\True Giá trị rút gọn của tổng $S$ bằng $%s$' % s_S
        m3_s = 'Giá trị rút gọn của tổng $S$ bằng $\\frac{%s}{%s}$' % (m_last - 1, m_last)
        lg_m3_d = '''Ta có $2S = 1 - \\frac{1}{%s} = \\frac{%s}{%s} \\Rightarrow S = \\frac{%s}{%s} : 2 = %s$. Do đó mệnh đề đúng.''' % (m_last, m_last - 1, m_last, m_last - 1, m_last, s_S)
        lg_m3_s = '''$\\frac{%s}{%s}$ là giá trị của $2S$, còn $S = %s$. Do đó mệnh đề sai.''' % (m_last - 1, m_last, s_S)

        m4_d = '\\True Giá trị của tổng $S$ nhỏ hơn $0,5$'
        m4_s = 'Giá trị của tổng $S$ lớn hơn $0,5$'
        lg_m4_d = '''Ta có $S = %s < \\frac{%s,5}{%s} = 0,5$. Do đó mệnh đề đúng.''' % (s_S, s_num, m_last)
        lg_m4_s = '''Vì $2S = 1 - \\frac{1}{%s} < 1$ nên $S < 0,5$. Do đó mệnh đề sai.''' % m_last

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
