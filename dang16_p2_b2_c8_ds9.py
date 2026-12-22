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


def bt_dang16_p2_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    def fmt_frac(num, den):
        fr = Fraction(num, den)
        if fr.denominator == 1:
            return str(fr.numerator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    if dang == '1':
        dice_pairs = [(a, b) for a in range(1, 7) for b in range(1, 7)]
        noidungcauhoi = ('Gieo đồng thời hai con xúc xắc cân đối, đồng chất I và II.')

        # Ý 1: Tổng bằng s1
        s1 = random.choice([3, 4, 5, 6, 8, 9, 10, 11])
        e_pairs = [(a, b) for a, b in dice_pairs if a + b == s1]
        nE = len(e_pairs)
        pE_true = fmt_frac(nE, 36)
        pE_false = fmt_frac(max(1, nE - 1), 36)
        if pE_false == pE_true:
            pE_false = fmt_frac(nE + 1, 36)
        e_str = '; '.join('(%s, %s)' % p for p in e_pairs)
        nb_da_1_d = '\\True Xác suất của biến cố $E$: ``Tổng số chấm xuất hiện trên hai con xúc xắc bằng $%s$\'\' là $%s$' % (s1, pE_true)
        nb_da_1_s = 'Xác suất của biến cố $E$: ``Tổng số chấm xuất hiện trên hai con xúc xắc bằng $%s$\'\' là $%s$' % (s1, pE_false)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('Các kết quả thuận lợi cho biến cố $E$ là $%s$, suy ra $n(E) = %s$.\\\\\nVậy $P(E) = \\dfrac{%s}{36} = %s$.' % (e_str, nE, nE, pE_true))

        # Ý 2: Tổng bằng a hoặc b
        a_s, b_s = random.choice([(4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (4, 10)])
        f_a = [(x, y) for x, y in dice_pairs if x + y == a_s]
        f_b = [(x, y) for x, y in dice_pairs if x + y == b_s]
        nF = len(f_a) + len(f_b)
        pF_true = fmt_frac(nF, 36)
        pF_false = fmt_frac(nF - 1, 36)
        if pF_false == pF_true:
            pF_false = fmt_frac(nF + 1, 36)
        fa_str = '; '.join('(%s, %s)' % p for p in f_a)
        fb_str = '; '.join('(%s, %s)' % p for p in f_b)
        th_da_1_d = '\\True Xác suất của biến cố $F$: ``Tổng số chấm xuất hiện trên hai con xúc xắc bằng $%s$ hoặc $%s$\'\' là $%s$' % (a_s, b_s, pF_true)
        th_da_1_s = 'Xác suất của biến cố $F$: ``Tổng số chấm xuất hiện trên hai con xúc xắc bằng $%s$ hoặc $%s$\'\' là $%s$' % (a_s, b_s, pF_false)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('Tổng bằng $%s$ có $%s$ cặp: $%s$. Tổng bằng $%s$ có $%s$ cặp: $%s$.\\\\\nSuy ra $n(F) = %s$. Vậy $P(F) = \\dfrac{%s}{36} = %s$.' % (a_s, len(f_a), fa_str, b_s, len(f_b), fb_str, nF, nF, pF_true))

        # Ý 3: Tổng nhỏ hơn t1
        t1 = random.choice([4, 5, 6, 7])
        g_pairs = [(x, y) for x, y in dice_pairs if x + y < t1]
        nG = len(g_pairs)
        pG_true = fmt_frac(nG, 36)
        pG_false = fmt_frac(nG + 3, 36)
        if pG_false == pG_true:
            pG_false = fmt_frac(nG + 2, 36)
        sums_g = list(range(2, t1))
        counts_g = [str(sum(1 for x, y in dice_pairs if x + y == s)) for s in sums_g]
        vd_da_1_d = '\\True Xác suất của biến cố $G$: ``Tổng số chấm xuất hiện trên hai con xúc xắc nhỏ hơn $%s$\'\' là $%s$' % (t1, pG_true)
        vd_da_1_s = 'Xác suất của biến cố $G$: ``Tổng số chấm xuất hiện trên hai con xúc xắc nhỏ hơn $%s$\'\' là $%s$' % (t1, pG_false)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('Tổng nhỏ hơn $%s$ (tổng bằng $%s$) có $%s = %s$ kết quả thuận lợi.\\\\\nVậy $P(G) = \\dfrac{%s}{36} = %s$.' % (t1, '; '.join(str(s) for s in sums_g), ' + '.join(counts_g), nG, nG, pG_true))

        # Ý 4: Tổng lớn hơn hoặc bằng t2
        t2 = random.choice([8, 9, 10, 11])
        h_pairs = [(x, y) for x, y in dice_pairs if x + y >= t2]
        nH = len(h_pairs)
        pH_true = fmt_frac(nH, 36)
        pH_false = fmt_frac(max(1, nH - 2), 36)
        if pH_false == pH_true:
            pH_false = fmt_frac(nH + 2, 36)
        sums_h = list(range(t2, 13))
        detail_h = ', '.join('tổng bằng $%s$ ($%s$ cặp)' % (s, sum(1 for x, y in dice_pairs if x + y == s)) for s in sums_h)
        vdc_da_1_d = '\\True Xác suất của biến cố $H$: ``Tổng số chấm xuất hiện trên hai con xúc xắc lớn hơn hoặc bằng $%s$\'\' là $%s$' % (t2, pH_true)
        vdc_da_1_s = 'Xác suất của biến cố $H$: ``Tổng số chấm xuất hiện trên hai con xúc xắc lớn hơn hoặc bằng $%s$\'\' là $%s$' % (t2, pH_false)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('Tổng lớn hơn hoặc bằng $%s$ gồm %s, suy ra $n(H) = %s$.\\\\\nVậy $P(H) = \\dfrac{%s}{36} = %s$.' % (t2, detail_h, nH, nH, pH_true))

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
