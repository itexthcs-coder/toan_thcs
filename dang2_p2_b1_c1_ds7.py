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

def bt_dang2_p2_b1_c1_ds7(self):
    # Dạng 2: Nhận diện các phân số cùng biểu diễn một số hữu tỉ thập phân
    tu, mau = random.choice([(1, 8), (3, 8), (5, 8), (7, 8), (3, 4), (2, 5), (3, 5), (4, 5)])
    m_frac = Fraction(-tu, mau)
    m_dec = Decimal(-tu) / Decimal(mau)
    m_str = fmt_dec(m_dec)
    m_frac_str = fmt_vn(m_frac)

    k1, k2, k3, k4, k5 = random.sample([2, 3, 4, 5, 6, 7], 5)
    f1 = "\\dfrac{%d}{%d}" % (tu, -mau)
    f2 = "\\dfrac{%d}{%d}" % (-tu * k1, mau * k1)
    f3 = "\\dfrac{%d}{%d}" % (tu * k2, mau * k2)
    f4 = "\\dfrac{%d}{%d}" % (-tu * k3, mau * k3)
    f5 = "\\dfrac{%d}{%d}" % (tu * k4, -mau * k4)

    noidungcauhoi = (
        '''Xét số hữu tỉ $m = %s$ và năm phân số sau: $%s$; $%s$; $%s$; $%s$; $%s$.\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\draw[line width=1pt] (0,0) rectangle (8.5,1.2);
        \\draw[line width=1pt] (1.7,0)--(1.7,1.2) (3.4,0)--(3.4,1.2) (5.1,0)--(5.1,1.2) (6.8,0)--(6.8,1.2);
        \\node at (0.85,0.6) {$%s$};
        \\node at (2.55,0.6) {$%s$};
        \\node at (4.25,0.6) {$%s$};
        \\node at (5.95,0.6) {$%s$};
        \\node at (7.65,0.6) {$%s$};
        \\end{tikzpicture}
        \\end{center}'''
        % (m_str, f1, f2, f3, f4, f5, f1, f2, f3, f4, f5)
    )

    nb_da_1_d = '\\True Số hữu tỉ $m$ viết dưới dạng phân số tối giản có mẫu dương là $\\dfrac{-%d}{%d}$' % (tu, mau)
    nb_da_1_s = 'Số hữu tỉ $m$ viết dưới dạng phân số tối giản có mẫu dương là $\\dfrac{%d}{-%d}$' % (tu, mau)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Ta có $m = %s = %s = \\dfrac{-%d}{%d}$ (với mẫu số $%d > 0$).'''
        % (m_str, m_frac_str, tu, mau, mau)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Trong năm phân số đã cho có đúng $4$ phân số biểu diễn số hữu tỉ $m$'
    th_da_1_s = 'Trong năm phân số đã cho chỉ có đúng $3$ phân số biểu diễn số hữu tỉ $m$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Rút gọn các phân số ta được: $%s = %s$; $%s = %s$; $%s = %s$; $%s = %s$; còn $%s = \\dfrac{%d}{%d} \\neq %s$. Vậy có $4$ phân số biểu diễn $m$.'''
        % (f1, m_frac_str, f2, m_frac_str, f4, m_frac_str, f5, m_frac_str, f3, tu, mau, m_frac_str)
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Phân số $%s$ biểu diễn số đối của số hữu tỉ $m$' % f3
    vd_da_1_s = 'Phân số $%s$ biểu diễn số đối của số hữu tỉ $m$' % f1
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Số đối của $m = %s$ là $-m = \\dfrac{%d}{%d}$. Ta có $%s = \\dfrac{%d}{%d}$ nên $%s$ biểu diễn số đối của $m$.'''
        % (m_frac_str, tu, mau, f3, tu, mau, f3)
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Mọi phân số biểu diễn số hữu tỉ $m$ đều có tử số và mẫu số là hai số nguyên trái dấu'
    vdc_da_1_s = 'Tồn tại phân số biểu diễn số hữu tỉ $m$ có tử số và mẫu số đều là số nguyên âm'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Vì $m = %s < 0$ là số hữu tỉ âm nên mọi phân số $\\dfrac{a}{b} = m$ ($a, b \\in \\mathbb{Z}, b \\neq 0$) đều có $a$ và $b$ trái dấu.'''
        % m_str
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
