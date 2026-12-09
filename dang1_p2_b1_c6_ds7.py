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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_vn(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\frac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\frac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_int_vn(n):
    s = f"{int(n):,}".replace(",", "\\,")
    return s

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang1_p2_b1_c6_ds7(self):
    # Dạng 1: Nhận diện tỉ lệ thức từ các tỉ số dạng hỗn số và số thập phân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        configs = [
            ((1, 2), '1\\frac{1}{4}', '2,5', Fraction(5, 4), Fraction(5, 2)),
            ((1, 2), '1\\frac{3}{4}', '3,5', Fraction(7, 4), Fraction(7, 2)),
            ((2, 3), '1\\frac{1}{3}', '2', Fraction(4, 3), Fraction(2, 1)),
            ((3, 4), '1\\frac{1}{2}', '2', Fraction(3, 2), Fraction(2, 1)),
            ((2, 5), '1\\frac{1}{5}', '3', Fraction(6, 5), Fraction(3, 1)),
            ((1, 4), '1\\frac{1}{2}', '6', Fraction(3, 2), Fraction(6, 1)),
        ]
        (p, q), str_A1, str_A2, val_A1, val_A2 = random.choice(configs)
        val_r = Fraction(p, q)
        str_r = fmt_vn(val_r)

        k_b = random.choice([2, 3, 5])
        b1_num, b1_den = p * k_b, q * k_b * 2
        f_b1 = Fraction(b1_num, b1_den)
        f_b2 = f_b1 / val_r
        dec_b2 = Decimal(f_b2.numerator) / Decimal(f_b2.denominator)
        str_B1 = fmt_vn(f_b1)
        str_B2 = fmt_vn(dec_b2)

        k_c = random.choice([2, 3, 4])
        c1 = Decimal(-p * k_c) / Decimal(2)
        c2 = Decimal(q * k_c) / Decimal(2)
        str_C1 = fmt_vn(c1)
        str_C2 = fmt_vn(c2)
        str_neg_r = fmt_vn(-val_r)

        d1 = Fraction(-p, 5)
        d2 = d1 / val_r
        dec_d2 = Decimal(d2.numerator) / Decimal(d2.denominator)
        str_D1 = fmt_vn(d1)
        str_D2 = fmt_vn(dec_d2)

        noidungcauhoi = (
            '''Cho bốn tỉ số được tổng hợp trong bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Tỉ số $A$ & Tỉ số $B$ & Tỉ số $C$ & Tỉ số $D$ \\\\
\\hline
$%s : %s$ & $%s : %s$ & $(%s) : %s$ & $%s : (%s)$ \\\\
\\hline
\\end{tabular}
\\end{center}
Xét tính đúng sai của các khẳng định sau:'''
            % (str_A1, str_A2, str_B1, str_B2, str_C1, str_C2, str_D1, str_D2)
        )

        nb_da_1_d = '\\True Giá trị của tỉ số $A$ sau khi rút gọn về phân số tối giản là $%s$' % str_r
        nb_da_1_s = 'Giá trị của tỉ số $A$ sau khi rút gọn về phân số tối giản là $%s$' % fmt_vn(Fraction(q, p))
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Ta có $A = %s : %s = %s : %s = %s \\cdot %s = %s$.'''
            % (str_A1, str_A2, fmt_vn(val_A1), fmt_vn(val_A2), fmt_vn(val_A1), fmt_vn(Fraction(1, 1) / val_A2), str_r)
        )

        th_da_1_d = '\\True Hai tỉ số $A$ và $C$ không lập thành một tỉ lệ thức'
        th_da_1_s = 'Hai tỉ số $A$ và $C$ lập thành một tỉ lệ thức'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Ta có $C = (%s) : %s = %s$. Vì $%s \\neq %s$ nên hai tỉ số $A$ và $C$ không bằng nhau, do đó chúng không lập thành một tỉ lệ thức.'''
            % (str_C1, str_C2, str_neg_r, str_r, str_neg_r)
        )

        vd_da_1_d = '\\True Tỉ số $B$ và tỉ số $D$ lập thành tỉ lệ thức $%s : %s = %s : (%s)$' % (str_B1, str_B2, str_D1, str_D2)
        vd_da_1_s = 'Tỉ số $B$ và tỉ số $D$ không lập thành tỉ lệ thức vì có chứa số âm'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Ta có $B = %s : %s = %s$ và $D = %s : (%s) = %s$. Vì $B = D = %s$ nên hai tỉ số này lập thành tỉ lệ thức $%s : %s = %s : (%s)$.'''
            % (str_B1, str_B2, str_r, str_D1, str_D2, str_r, str_r, str_B1, str_B2, str_D1, str_D2)
        )

        vdc_da_1_d = '\\True Từ bốn tỉ số đã cho, ta lập được tất cả $3$ tỉ lệ thức khác nhau (không tính hoán vị hai vế)'
        vdc_da_1_s = 'Từ bốn tỉ số đã cho, ta chỉ lập được duy nhất $1$ tỉ lệ thức'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Vì $A = B = D = %s$ và $C = %s$ nên từ bốn tỉ số đã cho có ba tỉ số bằng nhau là $A, B, D$. Do đó ta lập được $3$ tỉ lệ thức khác nhau (không tính hoán vị hai vế) là $A = B$, $A = D$ và $B = D$.'''
            % (str_r, str_neg_r)
        )

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            if 1 <= count_true_answers([nb_da_1, th_da_1, vd_da_1, vdc_da_1]) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)
        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
