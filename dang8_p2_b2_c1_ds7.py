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
def bt_dang8_p2_b2_c1_ds7(self):
    # Dạng 8: Tính hợp lí với thừa số chung ẩn (số thập phân, hỗn số, tích tách đôi)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_int = random.choice([1, 2, 3, 4])
        chung = Fraction(2 * k_int + 1, 2)
        s_chung_dec = _fmt_dec(chung)
        s_chung_mix = '%s\\frac{1}{2}' % k_int
        double_chung = 2 * k_int + 1

        mau = random.choice([4, 5])
        t2 = random.choice([i for i in range(1, mau) if math.gcd(i, mau) == 1])
        t1 = t2 + 2 * mau
        val_in = 3
        val_E = chung * val_in

        noidungcauhoi = ('''Cho biểu thức $E = %s \\cdot \\frac{%s}{%s} - %s \\cdot \\frac{%s}{%s} + %s \\cdot 0,5$.''' % (s_chung_dec, t1, mau, s_chung_mix, t2, mau, double_chung))

        m1_d = '\\True Ba hạng tử của biểu thức $E$ đều có thể đưa về dạng tích chứa thừa số chung là $%s$' % s_chung_dec
        m1_s = 'Hạng tử cuối cùng $%s \\cdot 0,5$ có giá trị bằng $%s$' % (double_chung, double_chung)
        lg_m1_d = '''Ta có $%s = %s$ và $%s \\cdot 0,5 = %s \\cdot 1$. Vậy cả ba hạng tử đều chứa thừa số chung $%s$. Do đó mệnh đề đúng.''' % (s_chung_mix, s_chung_dec, double_chung, s_chung_dec, s_chung_dec)
        lg_m1_s = '''Ta có $%s \\cdot 0,5 = %s \\cdot \\frac{1}{2} = %s \\neq %s$. Do đó mệnh đề sai.''' % (double_chung, double_chung, s_chung_dec, double_chung)

        m2_d = '\\True Đặt thừa số chung ra ngoài, ta được $E = %s \\cdot \\left(\\frac{%s}{%s} - \\frac{%s}{%s} + 1\\right)$' % (s_chung_dec, t1, mau, t2, mau)
        m2_s = 'Đặt thừa số chung ra ngoài, ta được $E = %s \\cdot \\left(\\frac{%s}{%s} - \\frac{%s}{%s}\\right)$' % (s_chung_dec, t1, mau, t2, mau)
        lg_m2_d = '''Áp dụng tính chất phân phối, ta có $E = %s \\cdot \\frac{%s}{%s} - %s \\cdot \\frac{%s}{%s} + %s \\cdot 1 = %s \\cdot \\left(\\frac{%s}{%s} - \\frac{%s}{%s} + 1\\right)$. Do đó mệnh đề đúng.''' % (s_chung_dec, t1, mau, s_chung_dec, t2, mau, s_chung_dec, s_chung_dec, t1, mau, t2, mau)
        lg_m2_s = '''Khi đặt $%s$ làm thừa số chung từ hạng tử cuối cùng $%s = %s \\cdot 1$, trong ngoặc phải còn lại $+ 1$. Do đó mệnh đề sai.''' % (s_chung_dec, s_chung_dec, s_chung_dec)

        m3_d = '\\True Giá trị của biểu thức trong ngoặc $\\left(\\frac{%s}{%s} - \\frac{%s}{%s} + 1\\right)$ bằng $3$' % (t1, mau, t2, mau)
        m3_s = 'Giá trị của biểu thức trong ngoặc $\\left(\\frac{%s}{%s} - \\frac{%s}{%s} + 1\\right)$ bằng $2$' % (t1, mau, t2, mau)
        lg_m3_d = '''Ta có $\\frac{%s}{%s} - \\frac{%s}{%s} + 1 = \\frac{%s}{%s} + 1 = 2 + 1 = 3$. Do đó mệnh đề đúng.''' % (t1, mau, t2, mau, t1 - t2, mau)
        lg_m3_s = '''Ta có $\\frac{%s}{%s} - \\frac{%s}{%s} + 1 = 2 + 1 = 3 \\neq 2$. Do đó mệnh đề sai.''' % (t1, mau, t2, mau)

        m4_d = '\\True Kết quả cuối cùng của biểu thức $E$ là $%s$' % _fmt_dec(val_E)
        m4_s = 'Kết quả cuối cùng của biểu thức $E$ là $%s$' % _fmt_dec(chung * 2)
        lg_m4_d = '''Ta có $E = %s \\cdot 3 = %s$. Do đó mệnh đề đúng.''' % (s_chung_dec, _fmt_dec(val_E))
        lg_m4_s = '''Ta có $E = %s \\cdot 3 = %s \\neq %s$. Do đó mệnh đề sai.''' % (s_chung_dec, _fmt_dec(val_E), _fmt_dec(chung * 2))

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
