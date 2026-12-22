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


def bt_dang17_p2_b2_c8_ds9(self):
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
        ball_sets = [
            [1, 2, 3, 4],
            [1, 2, 3, 4, 5],
            [2, 3, 4, 5],
            [2, 3, 4, 5, 6],
            [1, 2, 3, 4, 5, 6]
        ]
        balls = random.choice(ball_sets)
        n = len(balls)
        balls_str = '; '.join(str(b) for b in balls)
        pairs = list(itertools.combinations(balls, 2))
        n_omega = len(pairs)
        omega_str = '; '.join('\\{%s, %s\\}' % p for p in pairs)
        wrong_omega = n * (n - 1)

        noidungcauhoi = ('Một túi đựng $%s$ viên bi có cùng khối lượng và kích thước, được đánh số $%s$. Lấy ngẫu nhiên đồng thời hai viên bi từ trong túi.' % (n, balls_str))

        # Ý 1: Không gian mẫu
        nb_da_1_d = '\\True Không gian mẫu của phép thử gồm $%s$ kết quả đồng khả năng' % n_omega
        nb_da_1_s = 'Không gian mẫu của phép thử gồm $%s$ kết quả đồng khả năng' % wrong_omega
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('Vì lấy đồng thời hai viên bi nên không phân biệt thứ tự: $\\Omega = \\{%s\\}$, suy ra $n(\\Omega) = %s$.' % (omega_str, n_omega))

        # Ý 2: Tích hai số lớn hơn T
        prods = sorted(set(a * b for a, b in pairs))
        t_prod = prods[len(prods) // 3]
        a_pairs = [(a, b) for a, b in pairs if a * b > t_prod]
        nA = len(a_pairs)
        pA_true = fmt_frac(nA, n_omega)
        pA_false = fmt_frac(max(1, nA - 1), n_omega)
        if pA_false == pA_true:
            pA_false = fmt_frac(min(n_omega - 1, nA + 1), n_omega)
        a_str = '; '.join('\\{%s, %s\\}' % p for p in a_pairs)
        th_da_1_d = '\\True Xác suất của biến cố $A$: ``Tích hai số ghi trên hai viên bi lớn hơn $%s$\'\' là $%s$' % (t_prod, pA_true)
        th_da_1_s = 'Xác suất của biến cố $A$: ``Tích hai số ghi trên hai viên bi lớn hơn $%s$\'\' là $%s$' % (t_prod, pA_false)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('Các kết quả thuận lợi cho biến cố $A$ là $%s$, suy ra $n(A) = %s$.\\\\\nVậy $P(A) = \\dfrac{%s}{%s} = %s$.' % (a_str, nA, nA, n_omega, pA_true))

        # Ý 3: Tổng hai số là số nguyên tố
        b_pairs = [(a, b) for a, b in pairs if is_prime(a + b)]
        nB = len(b_pairs)
        pB_true = fmt_frac(nB, n_omega)
        pB_false = fmt_frac(max(1, nB - 1), n_omega)
        if pB_false == pB_true:
            pB_false = fmt_frac(min(n_omega - 1, nB + 1), n_omega)
        b_str = ', '.join('\\{%s, %s\\} \\text{ (tổng } %s\\text{)}' % (a, b, a + b) for a, b in b_pairs)
        vd_da_1_d = '\\True Xác suất của biến cố $B$: ``Tổng hai số ghi trên hai viên bi là một số nguyên tố\'\' là $%s$' % pB_true
        vd_da_1_s = 'Xác suất của biến cố $B$: ``Tổng hai số ghi trên hai viên bi là một số nguyên tố\'\' là $%s$' % pB_false
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('Các kết quả thuận lợi cho biến cố $B$ là %s, suy ra $n(B) = %s$.\\\\\nVậy $P(B) = \\dfrac{%s}{%s} = %s$.' % (b_str, nB, nB, n_omega, pB_true))

        # Ý 4: Có ít nhất một viên ghi số chẵn (hoặc lẻ)
        par_target = random.choice(['chẵn', 'lẻ'])
        if par_target == 'chẵn':
            bad_pairs = [(a, b) for a, b in pairs if a % 2 == 1 and b % 2 == 1]
            opp_label = 'toàn số lẻ'
        else:
            bad_pairs = [(a, b) for a, b in pairs if a % 2 == 0 and b % 2 == 0]
            opp_label = 'toàn số chẵn'
        n_bad = len(bad_pairs)
        nC = n_omega - n_bad
        pC_true = fmt_frac(nC, n_omega)
        pC_false = fmt_frac(max(1, nC - 1), n_omega)
        if pC_false == pC_true:
            pC_false = fmt_frac(min(n_omega - 1, nC + 1), n_omega)
        bad_str = '; '.join('\\{%s, %s\\}' % p for p in bad_pairs)
        vdc_da_1_d = '\\True Xác suất của biến cố $C$: ``Hai viên bi lấy ra có ít nhất một viên ghi số %s\'\' là $%s$' % (par_target, pC_true)
        vdc_da_1_s = 'Xác suất của biến cố $C$: ``Hai viên bi lấy ra có ít nhất một viên ghi số %s\'\' là $%s$' % (par_target, pC_false)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('Chỉ có $%s$ kết quả gồm %s là $%s$ nên có $%s - %s = %s$ kết quả thuận lợi cho biến cố $C$.\\\\\nVậy $P(C) = \\dfrac{%s}{%s} = %s$.' % (n_bad, opp_label, bad_str, n_omega, n_bad, nC, nC, n_omega, pC_true))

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
