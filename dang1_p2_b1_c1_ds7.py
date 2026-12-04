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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return "-\\dfrac{%d}{%d}" % (abs(val.numerator), val.denominator)
        return "\\dfrac{%d}{%d}" % (val.numerator, val.denominator)
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
        s = s.replace('.', ',')
    return s

def fmt_dec(val_dec):
    s = format(val_dec, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
        s = s.replace('.', ',')
    return s

def bt_dang1_p2_b1_c1_ds7(self):
    # Dạng 1: Phân tích cấu tạo và điều kiện của số hữu tỉ
    int_x = random.choice([-6, -5, -4, -3, -2, 2, 3, 4, 5, 6])
    dec_part = random.choice([25, 75])
    x_dec = Decimal(str(int_x)) + (Decimal(str(dec_part)) / Decimal('100') if int_x > 0 else -Decimal(str(dec_part)) / Decimal('100'))
    x_frac = Fraction(x_dec)
    x_str = fmt_dec(x_dec)
    x_frac_str = fmt_vn(x_frac)
    x_frac_sai = fmt_vn(Fraction(x_frac.numerator + 2, x_frac.denominator))

    m_y = random.choice([-12, -9, -7, -5, 5, 7, 9, 12])

    whole_z = random.choice([2, 3, 4, 5])
    den_z = random.choice([3, 4, 5, 8])
    num_z = random.randint(1, den_z - 1)
    while math.gcd(num_z, den_z) != 1:
        num_z = random.randint(1, den_z - 1)
    z_frac = Fraction(-(whole_z * den_z + num_z), den_z)
    z_doi = -z_frac
    z_mix_str = "-%d\\dfrac{%d}{%d}" % (whole_z, num_z, den_z)
    z_doi_str = fmt_vn(z_doi)
    z_sai_str = fmt_vn(Fraction(whole_z * den_z - num_z, den_z))

    num_t = random.choice([-15, -12, -8, 8, 12, 15])

    noidungcauhoi = (
        '''Cho các biểu thức số sau: $x = %s$; $y = \\dfrac{0}{%s}$; $z = %s$; $t = \\dfrac{%s}{0}$.\\
        \\begin{center}
        \\begin{tabular}{|c|c|c|c|c|}
        \\hline
        Kí hiệu & $x$ & $y$ & $z$ & $t$ \\\\
        \\hline
        Biểu thức & $%s$ & $\\dfrac{0}{%s}$ & $%s$ & $\\dfrac{%s}{0}$ \\\\
        \\hline
        \\end{tabular}
        \\end{center}'''
        % (x_str, m_y, z_mix_str, num_t, x_str, m_y, z_mix_str, num_t)
    )

    nb_da_1_d = '\\True Số $x$ viết được dưới dạng phân số tối giản là $%s$' % x_frac_str
    nb_da_1_s = 'Số $x$ viết được dưới dạng phân số tối giản là $%s$' % x_frac_sai
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Ta có $x = %s = \\dfrac{%d}{100} = %s$ là phân số tối giản.'''
        % (x_str, int(x_dec * 100), x_frac_str)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Biểu thức $y$ là một số hữu tỉ vì $0 \\in \\mathbb{Z}$, $%s \\in \\mathbb{Z}$ và $%s \\neq 0$' % (m_y, m_y)
    th_da_1_s = 'Biểu thức $y$ không phải là số hữu tỉ vì có tử số bằng $0$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Vì $0 \\in \\mathbb{Z}$, $%s \\in \\mathbb{Z}$ và $%s \\neq 0$ nên $y = \\dfrac{0}{%s} = 0$ viết được dưới dạng phân số $\\dfrac{a}{b}$ với $a, b \\in \\mathbb{Z}, b \\neq 0$. Do đó $y$ là số hữu tỉ.'''
        % (m_y, m_y, m_y)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Số $z$ là số hữu tỉ âm và có số đối là $%s$' % z_doi_str
    vd_da_1_s = 'Số $z$ là số hữu tỉ âm và có số đối là $%s$' % z_sai_str
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Ta có $z = %s = -\\dfrac{%d \\cdot %d + %d}{%d} = %s < 0$, nên $z$ là số hữu tỉ âm và có số đối là $%s$.'''
        % (z_mix_str, whole_z, den_z, num_z, den_z, fmt_vn(z_frac), z_doi_str)
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Trong bốn biểu thức đã cho chỉ có đúng $3$ biểu thức biểu diễn số hữu tỉ'
    vdc_da_1_s = 'Cả bốn biểu thức $x, y, z, t$ đều thuộc tập hợp số hữu tỉ $\\mathbb{Q}$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Các biểu thức $x, y, z$ đều viết được dưới dạng phân số có mẫu khác $0$ nên thuộc $\\mathbb{Q}$. Riêng biểu thức $t = \\dfrac{%s}{0}$ có mẫu số bằng $0$ nên không xác định và không phải là số hữu tỉ. Vậy chỉ có $3$ số hữu tỉ.'''
        % num_t
    )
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

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn\n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{\n' +
               '\\begin{enumEX}[a)]{1}\n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}}\n' +
               '\\end{ex}\n' +
               '\\end{minipage}\n\n')
    return content
