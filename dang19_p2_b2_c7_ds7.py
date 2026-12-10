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


def vn_num(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def fmt_frac(f):
    if f.denominator == 1:
        return str(f.numerator)
    if f.numerator < 0:
        return '-\\frac{%s}{%s}' % (abs(f.numerator), f.denominator)
    return '\\frac{%s}{%s}' % (f.numerator, f.denominator)

def fmt_term(coef, deg, var='x', is_first=False):
    if coef == 0:
        return ''
    if isinstance(coef, Fraction):
        sign = '-' if coef < 0 else ('+' if not is_first else '')
        ac = abs(coef)
        if deg == 0:
            c_str = fmt_frac(ac)
        elif ac == 1:
            c_str = ''
        else:
            c_str = fmt_frac(ac)
    else:
        sign = '-' if coef < 0 else ('+' if not is_first else '')
        ac = abs(coef)
        if deg == 0:
            c_str = vn_num(ac)
        elif ac == 1:
            c_str = ''
        else:
            c_str = vn_num(ac)
    if deg == 0:
        v_str = ''
    elif deg == 1:
        v_str = var
    else:
        v_str = '%s^%s' % (var, deg)
    if is_first:
        return '%s%s%s' % (sign, c_str, v_str)
    else:
        return ' %s %s%s' % (sign, c_str, v_str)

def fmt_poly(terms, var='x', is_first=True):
    res = ''
    first = is_first
    for coef, deg in terms:
        if coef != 0:
            res += fmt_term(coef, deg, var, is_first=first)
            first = False
    return res if res else '0'

def bt_dang19_p2_b2_c7_ds7(self):
    # Dạng 19: Bài toán thực tế 4 - Doanh thu, chi phí, lợi nhuận và điểm hòa vốn
    cp_sp = random.choice([100, 120, 150])
    loi_sp = random.choice([50, 80, 100])
    gia_ban = cp_sp + loi_sp
    x_hoa_von = random.choice([150, 200, 225, 250])
    cp_cd_nghin = loi_sp * x_hoa_von
    cp_cd_trieu = vn_num(cp_cd_nghin / 1000)

    noidungcauhoi = ('''Một xưởng sản xuất đồ thủ công mỹ nghệ có chi phí cố định hằng tháng là $%s$ triệu đồng và chi phí nguyên vật liệu, nhân công để làm ra mỗi sản phẩm là $%s$ nghìn đồng. Xưởng bán mỗi sản phẩm với giá $%s$ nghìn đồng. Gọi $x$ là số sản phẩm xưởng sản xuất và bán hết trong tháng ($x \\in \\mathbb{N}$).'''
                     % (cp_cd_trieu, cp_sp, gia_ban))

    nb_da_1_d = '\\True Đa thức biểu thị tổng doanh thu của xưởng trong tháng (đơn vị: nghìn đồng) là $R(x) = %sx$' % gia_ban
    nb_da_1_s = 'Đa thức biểu thị tổng doanh thu của xưởng trong tháng (đơn vị: nghìn đồng) là $R(x) = %sx$' % cp_sp
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Bán mỗi sản phẩm được $%s$ nghìn đồng nên bán $x$ sản phẩm thu được tổng doanh thu là $R(x) = %sx$ (nghìn đồng).'''
                    % (gia_ban, gia_ban))
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Đa thức biểu thị tổng chi phí của xưởng trong tháng (đơn vị: nghìn đồng) là $C(x) = %sx + %s$' % (cp_sp, f'{cp_cd_nghin:,}'.replace(',', '\\,'))
    th_da_1_s = 'Đa thức biểu thị tổng chi phí của xưởng trong tháng (đơn vị: nghìn đồng) là $C(x) = %sx + %s$' % (cp_sp, cp_cd_trieu)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Đổi $%s$ triệu đồng $= %s$ nghìn đồng. Tổng chi phí sản xuất $x$ sản phẩm gồm chi phí biến đổi $%sx$ nghìn đồng và chi phí cố định $%s$ nghìn đồng nên $C(x) = %sx + %s$ (nghìn đồng).'''
                    % (cp_cd_trieu, f'{cp_cd_nghin:,}'.replace(',', '\\,'), cp_sp, f'{cp_cd_nghin:,}'.replace(',', '\\,'), cp_sp, f'{cp_cd_nghin:,}'.replace(',', '\\,')))
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Đa thức biểu thị lợi nhuận của xưởng trong tháng (đơn vị: nghìn đồng) là $L(x) = %sx - %s$' % (loi_sp, f'{cp_cd_nghin:,}'.replace(',', '\\,'))
    vd_da_1_s = 'Đa thức biểu thị lợi nhuận của xưởng trong tháng (đơn vị: nghìn đồng) là $L(x) = %sx + %s$' % (loi_sp, f'{cp_cd_nghin:,}'.replace(',', '\\,'))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Lợi nhuận bằng tổng doanh thu trừ đi tổng chi phí:\\\\
    $L(x) = R(x) - C(x) = %sx - (%sx + %s) = %sx - %s$ (nghìn đồng).'''
                    % (gia_ban, cp_sp, f'{cp_cd_nghin:,}'.replace(',', '\\,'), loi_sp, f'{cp_cd_nghin:,}'.replace(',', '\\,')))
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Nghiệm của đa thức lợi nhuận $L(x)$ là $x = %s$, nghĩa là xưởng phải bán được $%s$ sản phẩm trong tháng mới đạt điểm hòa vốn' % (x_hoa_von, x_hoa_von)
    vdc_da_1_s = 'Xưởng chỉ cần bán được $100$ sản phẩm trong tháng là đạt điểm hòa vốn'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Điểm hòa vốn đạt được khi lợi nhuận bằng $0$, tức là $L(x) = 0 \\Leftrightarrow %sx - %s = 0 \\Leftrightarrow %sx = %s \\Leftrightarrow x = %s$.\\\\
    Vậy nghiệm của đa thức $L(x)$ là $x = %s$, cho biết xưởng phải bán được $%s$ sản phẩm trong tháng mới đạt điểm hòa vốn.'''
                     % (loi_sp, f'{cp_cd_nghin:,}'.replace(',', '\\,'), loi_sp, f'{cp_cd_nghin:,}'.replace(',', '\\,'), x_hoa_von, x_hoa_von, x_hoa_von))
    list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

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
