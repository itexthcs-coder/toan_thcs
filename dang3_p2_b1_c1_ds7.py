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

def bt_dang3_p2_b1_c1_ds7(self):
    # Dạng 3: Tìm điều kiện của tham số nguyên để biểu thức là số hữu tỉ
    p = random.choice([2, 3, 4, 5])
    q = random.choice([2, 3, 4, 5])
    while p == q:
        q = random.choice([2, 3, 4, 5])

    val_n0 = Fraction(-p, q)
    val_n1 = Fraction(1 - p, 1 + q)
    while val_n1.denominator in [1, 2, 4, 5, 8, 10]:
        q = random.choice([2, 3, 5, 6, 7])
        val_n1 = Fraction(1 - p, 1 + q)

    noidungcauhoi = (
        '''Cho biểu thức $A = \\dfrac{n - %d}{n + %d}$ với $n$ là số nguyên ($n \\in \\mathbb{Z}$).'''
        % (p, q)
    )

    nb_da_1_d = '\\True Với $n = -%d$ thì $A$ không phải là một số hữu tỉ' % q
    nb_da_1_s = 'Với $n = -%d$ thì $A$ là một số hữu tỉ bằng $0$' % q
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Khi $n = -%d$ thì mẫu số $n + %d = -%d + %d = 0$, biểu thức $A$ không xác định nên không là số hữu tỉ.'''
        % (q, q, q, q)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Với $n = %d$ thì $A$ là số hữu tỉ không âm và cũng không dương' % p
    th_da_1_s = 'Với $n = %d$ thì $A$ là số hữu tỉ dương' % p
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Khi $n = %d$ thì $A = \\dfrac{%d - %d}{%d + %d} = \\dfrac{0}{%d} = 0$. Số $0$ là số hữu tỉ không âm và cũng không dương.'''
        % (p, p, p, p, q, p + q)
    )
    list_th_2 = [loigiai_th_1]

    val_n0_doi = -val_n0
    vd_da_1_d = '\\True Với $n = 0$ thì số đối của $A$ là $%s$' % fmt_vn(val_n0_doi)
    vd_da_1_s = 'Với $n = 0$ thì số đối của $A$ là $%s$' % fmt_vn(val_n0)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Khi $n = 0$ thì $A = \\dfrac{0 - %d}{0 + %d} = %s$. Do đó số đối của $A$ là $%s$.'''
        % (p, q, fmt_vn(val_n0), fmt_vn(val_n0_doi))
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Với mọi số nguyên $n \\neq -%d$, giá trị của $A$ luôn thuộc tập hợp $\\mathbb{Q}$' % q
    vdc_da_1_s = 'Chỉ khi $n - %d$ chia hết cho $n + %d$ thì $A$ mới là số hữu tỉ' % (p, q)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Với mọi $n \\in \\mathbb{Z}$ và $n \\neq -%d$ thì tử số $n - %d \\in \\mathbb{Z}$, mẫu số $n + %d \\in \\mathbb{Z}$ và $n + %d \\neq 0$, nên $A = \\dfrac{n - %d}{n + %d}$ luôn là số hữu tỉ.'''
        % (q, p, q, q, p, q)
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
