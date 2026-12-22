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


def bt_dang18_p2_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    def fmt_frac(num, den):
        fr = Fraction(num, den)
        if fr.denominator == 1:
            return str(fr.numerator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    def is_prime(val):
        if val < 2:
            return False
        for d in range(2, int(val ** 0.5) + 1):
            if val % d == 0:
                return False
        return True

    if dang == '1':
        bag_configs = [
            ([2, 3, 4], [5, 6], 2, 2),
            ([1, 2, 3], [4, 5], 2, 2),
            ([1, 2, 3], [4, 5, 6], 2, 2),
            ([2, 3, 4], [5, 6, 7], 2, 3),
            ([1, 2, 3, 4], [5, 6], 2, 3),
            ([2, 3, 4, 5], [6, 7], 2, 3)
        ]
        bag1, bag2, d1, d2 = random.choice(bag_configs)
        n1, n2 = len(bag1), len(bag2)
        omega = [(a, b) for a in bag1 for b in bag2]
        n_omega = len(omega)
        omega_str = '; '.join('(%s, %s)' % p for p in omega)
        b1_str = '; '.join(str(x) for x in bag1)
        b2_str = '; '.join(str(x) for x in bag2)

        noidungcauhoi = ('Có hai túi I và II. Túi I chứa $%s$ tấm thẻ đánh số $%s$. Túi II chứa $%s$ tấm thẻ đánh số $%s$. Từ mỗi túi I và II, rút ngẫu nhiên một tấm thẻ.' % (n1, b1_str, n2, b2_str))

        # Ý 1: Chênh nhau d1 đơn vị
        a_pairs = [(a, b) for a, b in omega if abs(a - b) == d1]
        nA = len(a_pairs)
        pA_true = fmt_frac(nA, n_omega)
        pA_false = fmt_frac(max(1, nA - 1), n_omega)
        if pA_false == pA_true:
            pA_false = fmt_frac(nA + 1, n_omega)
        a_str = '; '.join('(%s, %s)' % p for p in a_pairs)
        nb_da_1_d = '\\True Xác suất của biến cố $A$: ``Hai số ghi trên hai tấm thẻ chênh nhau $%s$ đơn vị\'\' là $%s$' % (d1, pA_true)
        nb_da_1_s = 'Xác suất của biến cố $A$: ``Hai số ghi trên hai tấm thẻ chênh nhau $%s$ đơn vị\'\' là $%s$' % (d1, pA_false)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('Không gian mẫu $\\Omega = \\{%s\\}$ có $%s$ phần tử. Các kết quả chênh nhau $%s$ đơn vị là $%s$, suy ra $n(A) = %s$.\\\\\nVậy $P(A) = \\dfrac{%s}{%s} = %s$.' % (omega_str, n_omega, d1, a_str, nA, nA, n_omega, pA_true))

        # Ý 2: Chênh nhau lớn hơn d2 đơn vị
        b_pairs = [(a, b) for a, b in omega if abs(a - b) > d2]
        nB = len(b_pairs)
        pB_true = fmt_frac(nB, n_omega)
        pB_false = fmt_frac(max(1, nB - 1), n_omega)
        if pB_false == pB_true:
            pB_false = fmt_frac(min(n_omega - 1, nB + 1), n_omega)
        b_str = '; '.join('(%s, %s)' % p for p in b_pairs)
        th_da_1_d = '\\True Xác suất của biến cố $B$: ``Hai số ghi trên hai tấm thẻ chênh nhau lớn hơn $%s$ đơn vị\'\' là $%s$' % (d2, pB_true)
        th_da_1_s = 'Xác suất của biến cố $B$: ``Hai số ghi trên hai tấm thẻ chênh nhau lớn hơn $%s$ đơn vị\'\' là $%s$' % (d2, pB_false)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('Các kết quả thuận lợi cho biến cố $B$ là $%s$, suy ra $n(B) = %s$.\\\\\nVậy $P(B) = \\dfrac{%s}{%s} = %s$.' % (b_str, nB, nB, n_omega, pB_true))

        # Ý 3: Tích là số chẵn (hoặc lẻ)
        prod_mode = random.choice(['chẵn', 'lẻ'])
        if prod_mode == 'chẵn':
            c_pairs = [(a, b) for a, b in omega if (a * b) % 2 == 0]
        else:
            c_pairs = [(a, b) for a, b in omega if (a * b) % 2 == 1]
        nC = len(c_pairs)
        pC_true = fmt_frac(nC, n_omega)
        pC_false = fmt_frac(max(1, nC - 1), n_omega)
        if pC_false == pC_true:
            pC_false = fmt_frac(min(n_omega - 1, nC + 1), n_omega)
        c_str = '; '.join('(%s, %s)' % p for p in c_pairs)
        vd_da_1_d = '\\True Xác suất của biến cố $C$: ``Tích hai số ghi trên hai tấm thẻ là một số %s\'\' là $%s$' % (prod_mode, pC_true)
        vd_da_1_s = 'Xác suất của biến cố $C$: ``Tích hai số ghi trên hai tấm thẻ là một số %s\'\' là $%s$' % (prod_mode, pC_false)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('Các kết quả thuận lợi cho biến cố $C$ là $%s$, suy ra $n(C) = %s$.\\\\\nVậy $P(C) = \\dfrac{%s}{%s} = %s$.' % (c_str, nC, nC, n_omega, pC_true))

        # Ý 4: Tổng là số nguyên tố
        d_pairs = [(a, b) for a, b in omega if is_prime(a + b)]
        nD = len(d_pairs)
        pD_true = fmt_frac(nD, n_omega)
        pD_false = fmt_frac(max(1, nD - 1), n_omega)
        if pD_false == pD_true:
            pD_false = fmt_frac(min(n_omega - 1, nD + 1), n_omega)
        d_str = ', '.join('(%s, %s) \\text{ (tổng } %s\\text{)}' % (a, b, a + b) for a, b in d_pairs)
        vdc_da_1_d = '\\True Xác suất của biến cố $D$: ``Tổng hai số ghi trên hai tấm thẻ là một số nguyên tố\'\' là $%s$' % pD_true
        vdc_da_1_s = 'Xác suất của biến cố $D$: ``Tổng hai số ghi trên hai tấm thẻ là một số nguyên tố\'\' là $%s$' % pD_false
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('Trong $%s$ cặp của $\\Omega$, các cặp có tổng là số nguyên tố gồm %s, suy ra $n(D) = %s$.\\\\\nVậy $P(D) = \\dfrac{%s}{%s} = %s$.' % (n_omega, d_str, nD, nD, n_omega, pD_true))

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

        combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                            [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
        random.shuffle(combined)
        shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
